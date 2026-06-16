import numpy as np
from scipy.sparse import csr_matrix

from .simulation import Simulation as sim
from .geometry import Geometry, Node, Assembly, Core, Planar, find_idx

def fdm_coupling(geo: Geometry):
    """ Calculate FDM coupling coefficients"""
    delx = Assembly.xpitch / float(Assembly.nx)
    dely = Assembly.ypitch / float(Assembly.ny)
    ng, nnode = sim.n_group, geo.n

    def set_coupl(self_id, neigh_id, bc_type, delta, is_zdir=False):
        d_self = geo.nodes[self_id].mat.D[g]
        alb = 1.e30

        if neigh_id is None:
            if (bc_type == "zero_flux"):
                return 2.*alb*d_self / (2.*d_self + alb*delta)
            elif (bc_type == "zero_incoming"):
                return d_self / (2.*d_self + 0.5*delta)
            else:
                return 0.0
        else:
            d_neigh = geo.nodes[neigh_id].mat.D[g]
            if is_zdir:
                delta_neigh = geo.nodes[neigh_id].delz
            else:
                delta_neigh = delta
            return 2.*d_self*d_neigh / (d_self*delta_neigh + d_neigh*delta)
        
    coupling = np.zeros((ng, nnode, 6), dtype=float)
    for g in range(ng):
        for n in range(nnode):
            node = geo.nodes[n]

            coupling[g, n, 0] = set_coupl(n, node.xp, geo.bc_east,   delx)
            coupling[g, n, 1] = set_coupl(n, node.xm, geo.bc_west,   delx)
            coupling[g, n, 2] = set_coupl(n, node.yp, geo.bc_south,  dely)
            coupling[g, n, 3] = set_coupl(n, node.ym, geo.bc_north,  dely)
            coupling[g, n, 4] = set_coupl(n, node.zp, geo.bc_top,    node.delz, True)
            coupling[g, n, 5] = set_coupl(n, node.zm, geo.bc_bottom, node.delz, True)

    return coupling

def construct_matrix(geo: Geometry):
    """ Contruct LHS Matrix in CSR Format"""
    nnode, npin, ng = geo.n, geo.np, sim.n_group
    nodes = geo.nodes
    delx = Assembly.xpitch / float(Assembly.nx)
    dely = Assembly.ypitch / float(Assembly.ny)
    cp = fdm_coupling(geo)

    cols = []
    rows = []
    vals = []
    for g in range(ng):
        for n, node in enumerate(nodes):
            row = n + nnode*g

            # Lower diagonal elements for scattering matrix
            for h in range(g):
                if node.mat.sigma_s[h,g] > 0.:
                    cols.append(row - nnode * (g - h))
                    rows.append(row)
                    vals.append(-node.mat.sigma_s[h,g])

            # Lower diagonal matrix element for z-direction
            if node.zm is not None:
                cols.append(row - npin)
                rows.append(row)
                vals.append(-cp[g, n, 5]/node.delz)

            # Lower diagonal matrix element for y-direction
            if node.ym is not None:
                cols.append(row - n + node.ym)
                rows.append(row)
                vals.append(-cp[g, n, 3]/dely)

            # Lower diagonal matrix element for x-direction 
            if node.xm is not None:
                cols.append(row - 1)
                rows.append(row)
                vals.append(-cp[g, n, 1]/delx)

            # Center diagonal matrix elementss
            cols.append(row)
            rows.append(row)
            val = float((cp[g, n, 0]+cp[g, n, 1]) / delx +
                        (cp[g, n, 2]+cp[g, n, 3]) / dely +
                        (cp[g, n, 4]+cp[g, n, 5]) / node.delz + 
                        node.mat.sigma_r[g])
            vals.append(val)

            # Upper diagonal matrix element for x-direction 
            if node.xp is not None:
                cols.append(row + 1)
                rows.append(row)
                vals.append(-cp[g, n, 0]/delx)

            # Upper diagonal matrix element for y-direction
            if node.yp is not None:
                cols.append(row + node.yp - n)
                rows.append(row)
                vals.append(-cp[g, n, 2]/dely)

            # Upper diagonal matrix element for z-direction
            if node.zp is not None:
                cols.append(row + npin)
                rows.append(row)
                vals.append(-cp[g, n, 4]/node.delz)

            # Upper diagonal elements for scattering matrix
            for h in range(g+1, ng):
                if node.mat.sigma_s[h,g] > 0.:
                    cols.append(row + nnode*(h-g))
                    rows.append(row)
                    vals.append(-node.mat.sigma_s[h,g])

    return csr_matrix((vals, (rows, cols)), shape=(ng*nnode, ng*nnode))

def get_fission_source(flux, nodes: Node):
    """ Calculate fission source """
    fission = np.zeros(nodes.size, dtype=float)
    i = 0
    for g in range(sim.n_group):
        for n, node in enumerate(nodes):
            fission[n] += flux[i] * node.mat.nusigma_f[g]
            i += 1

    return fission

def integrate(vals):
    """ Spatial integral """
    res = 0.0
    for n, val in enumerate(vals):
        res += val*sim.geometry.nodes[n].vol

    return res

def construct_vector(fission, nodes: Node):
    """ Construct RHS fission source vector """
    nnode = np.size(nodes)
    b = np.zeros(nnode*sim.n_group)
    i = 0
    for g in range(sim.n_group):
        for n, node in enumerate(nodes):
            b[i] = node.mat.chi[g] * fission[n] / sim.keff
            i += 1
    
    return b

def max_relative_error(a, b, eps=1e-12):
    a = np.asarray(a)
    b = np.asarray(b)
    return np.max(np.abs(a - b) / (np.abs(b) + eps))

def assembly_avg(vals, is_2D=True, is_flux=True):
    """Compute assembly-averaged values."""
    geo = sim.geometry

    nnode = geo.n
    nz, ny, nx = geo.nz, geo.ny, geo.nx
    ng = sim.n_group if is_flux else 1

    # Assembly boundaries
    z_edges = np.concatenate(([0], np.cumsum(Core.div)))
    y_edges = np.arange(0, ny + 1, Assembly.ny)
    x_edges = np.arange(0, nx + 1, Assembly.nx)

    # Determine output shape
    nz_out = 1 if is_2D else nz
    res = np.zeros((Planar.nx, Planar.ny, nz_out, ng), order='F')
    vol = np.zeros((Planar.nx, Planar.ny, nz_out), order='F')

    # ---- Loop nodes and accumulate volume-weighted values ----
    for g in range(ng):
        node_id = 0  # index over geo.nodes

        for k in range(nz):
            kk = find_idx(z_edges, k)
            planar = geo.core.planars[kk]

            for j in range(ny):
                jj = find_idx(y_edges, j)

                for i in range(nx):
                    ii = find_idx(x_edges, i)
                    asm = planar.map[jj, ii]
                    if asm is None:
                        continue

                    node = geo.nodes[node_id]

                    # Determine which z-slice the output goes to
                    kk_out = 0 if is_2D else k

                    # Accumulate
                    res[ii, jj, kk_out, g] += vals[g*nnode + node_id] * node.vol
                    if g == 0:
                        vol[ii, jj, kk_out] += node.vol

                    node_id += 1

    # ---- Normalize (avoid divide-by-zero) ----
    eps = 1e-12
    res = res / (vol[..., None] + eps)

    return res


def print_assembly(vals, is_flux=True, filename=None):
    """Print averaged values either to terminal or file."""
    nz = np.shape(vals)[2]
    ng = sim.n_group if is_flux else 1

    # --- Setup output target ---
    if filename is None:
        # Write to terminal
        output = None
        write = lambda s: print(s, end="")
    else:
        # Write to file
        output = open(filename, "w")
        write = lambda s: output.write(s)

    # --- Printing logic ---
    for g in range(ng):
        if ng > 1: write(f"Group : {g+1}\n")

        for k in range(nz):
            planar = vals[:, :, k, g]
            planar = np.fliplr(np.rot90(planar, k=-1))

            for row in planar:
                for dat in row:
                    if dat > 0.0:
                        write(f"{dat:.4f}  ")
                    else:
                        write("       ")  # blank spacing for zero/neg
                write("\n")  # newline at end of row
            write("\n")      # blank line between planes

    # --- Close file if opened ---
    if output is not None:
        output.close()

def print_pin(vals, is_flux=True, filename=None):
    """Print pin-wise values either to terminal or file."""
    geo = sim.geometry

    nnode = geo.n
    nz, ny, nx = geo.nz, geo.ny, geo.nx
    ng = sim.n_group if is_flux else 1

    z_edges = np.concatenate(([0], np.cumsum(Core.div)))
    y_edges = np.arange(0, ny + 1, Assembly.ny)
    x_edges = np.arange(0, nx + 1, Assembly.nx)

    # --- Setup output target ---
    if filename is None:
        # Write to terminal
        output = None
        write = lambda s: print(s, end="")
    else:
        # Write to file
        output = open(filename, "w")
        write = lambda s: output.write(s)

    for g in range(ng):
        if ng > 1: write(f"Group : {g+1}\n")
        node_id = 0
        for k in range(nz):
            kk = find_idx(z_edges, k)
            planar = geo.core.planars[kk]
    
            for j in range(ny):
                jj = find_idx(y_edges, j)
    
                for i in range(nx):
                    ii = find_idx(x_edges, i)
                    asm = planar.map[jj, ii]
                    if asm is None:
                        continue

                    write(f"{vals[g*nnode+node_id]:.4f}  ")
                    node_id += 1
                write("\n")
            write("\n")

def normalize_flux(flux):
    nodes = sim.geometry.nodes
    nnode = sim.geometry.n
    norm_factor = 0.0

    for g in range(sim.n_group):
        for n, node in enumerate(nodes):
            norm_factor += flux[g*nnode+n] * node.mat.sigma_f[g]
    
    return flux / norm_factor

def calculate_power(flux):
    nodes = sim.geometry.nodes
    nnode = sim.geometry.n
    power = np.zeros(nnode)

    for g in range(sim.n_group):
        for n, node in enumerate(nodes):
            power[n] += flux[g*nnode+n] * node.mat.sigma_f[g] * node.vol

    norm_factor = float(np.sum(power > 0.0)) / np.sum(power)
    
    return power*norm_factor

def criticality():
    """ Performing criticality calculation """
    from scipy.sparse.linalg import bicgstab

    nnode, ng = sim.geometry.n, sim.n_group
    max_iter = int(0.01*nnode*ng+1)
    
    A = construct_matrix(sim.geometry)

    if sim.flux is None:
        sim.flux = np.full(nnode*ng, 1.0)

    fission = get_fission_source(sim.flux, sim.geometry.nodes)
    fiss_total = integrate(fission)

    flux_err = 1.0
    fiss_err = 1.0
    print("      K-effective  Max flux rel. error  Max fission rel. error")
    i = 1
    while(flux_err > 1.e-5 or fiss_err > 1.e-5):
        fission_last = fission
        fiss_total_last = fiss_total
        flux_last = sim.flux
        keff_last = sim.keff
        b = construct_vector(fission_last, sim.geometry.nodes)
        sim.flux, _ = bicgstab(A, b, x0=flux_last, maxiter=max_iter)
        fission = get_fission_source(sim.flux, sim.geometry.nodes)
        fiss_total = integrate(fission)
        sim.keff = keff_last * fiss_total / fiss_total_last
        flux_err = max_relative_error(flux_last, sim.flux)
        fiss_err = max_relative_error(fission_last, fission)
        print(f" {i:4d}   {float(sim.keff):.5f}       "
              f"{float(flux_err):.4e}              "
              f"{float(fiss_err):.4e}")
        i += 1
        

    asm_flux = assembly_avg(sim.flux)
    sim.flux = normalize_flux(sim.flux)
    power = calculate_power(sim.flux)
    asm_power = assembly_avg(power, is_flux=False)
    print()
    print("Assembly-averaged values:")
    print("Power:")
    print_assembly(asm_power, is_flux=False)
    print("Flux:")
    print_assembly(asm_flux)
    print("Simulation completed normally.")
    
    






