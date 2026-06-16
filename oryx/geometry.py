import numpy as np
from typing import Optional

from .material import Material

class Assembly:
    """ A class for constructing assembly """
    
    nx = None  # Assembly size in x direction
    ny = None  # Assembly size in y direction
    xpitch = None  # Assembly pitch x
    ypitch = None  # Assembly pitch y

    def __init__(self, nx, ny, xpitch, ypitch):
        self.map = np.empty((0,0), dtype=Material)
        Assembly._set("Number of pin in x direction", "nx", nx)
        Assembly._set("Number of pin in y direction", "ny", ny)
        Assembly._set("Assembly pitch in x direction", "xpitch", xpitch)
        Assembly._set("Assembly pitch in y direction", "ypitch", ypitch)
        

    @classmethod
    def _set(cls, desc, attr, value):
        """Set or validate class-level assembly parameters."""
        current = getattr(cls, attr)

        if current is None:
            setattr(cls, attr, value)
        elif current != value:
            raise ValueError(f"{desc} must be the same for all assemblies.")


    def set_assembly(self, map):
        """" set assembly map """
        map = to_array("assembly map", map, Material)

        if map.size != Assembly.nx * Assembly.ny:
            raise ValueError(f"Assembly map size must be {Assembly.nx} x {Assembly.ny}")
        self.map = map.reshape((Assembly.ny, Assembly.nx))

class Planar:
    """A class to store planar data"""
    
    nx = None  # Number of assemblies in x direction
    ny = None  # Number of assemblies in y direction

    def __init__(self, nx, ny):
        self.map = np.empty((0,0), dtype=object)
        Planar._set("Number of assembly in x direction", "nx", nx)
        Planar._set("Number of assembly in y direction", "ny", ny)

    @classmethod
    def _set(cls, desc, attr, value):
        """Set or validate class-level planar parameters."""
        current = getattr(cls, attr)

        if current is None:
            setattr(cls, attr, value)
        elif current != value:
            raise ValueError(f"{desc} must be the same for all planars.")

    def set_planar(self, map):
        """ set planar map """
        map = to_array("planar map", map, object)
        
        if map.size != Planar.nx * Planar.ny:
            raise ValueError(f"planar map size must be {Planar.nx} x {Planar.ny}")
        self.map = map.reshape((Planar.ny, Planar.nx))

class Core:
    """A class to store core data (shared across all instances)."""

    # --- Static (class) attributes ---
    nz    = 0
    delta = np.empty((0,), dtype=float)
    div   = np.empty((0,), dtype=float)

    def __init__(self):
        # Instance-level map
        self.planars = np.empty((0,), dtype=object)

    def set_core(self, planars, delta, div):
        """Set core information (static) and map (instance)."""

        planars  = to_array("map",   planars, object)
        delta    = to_array("delta", delta,    float)
        div      = to_array("div",   div,      float)

        nz = planars.size

        # Validate sizes
        if delta.size != nz:
            raise ValueError(f"delta size must be {nz}, got {delta.size}")

        if div.size != nz:
            raise ValueError(f"div size must be {nz}, got {div.size}")

        # Set instance-level map
        self.planars = planars

        # --- Set static (class) variables ---
        Core.nz = nz
        Core.delta = delta
        Core.div = div

class Node:
    """A class to store node data."""

    def __init__(self):
        self.xp = None
        self.xm = None
        self.yp = None
        self.ym = None
        self.zp = None
        self.zm = None

        self.mat = None
        self.delz = None  # only node size in z direction, other directions are fixed
        self.vol = None


class Geometry:
    """A class for storing and manipulating oryx geometry data."""

    def __init__(self, core: Core):
        """Initialize with geometry."""
        self.core = core

        self.bc_west = None
        self.bc_east = None
        self.bc_north = None
        self.bc_south = None
        self.bc_top = None
        self.bc_bottom = None
        
        self.n = 0  # Total number of pins
        self.np = 0 # Number of pins per planar
        self.nx = 0
        self.ny = 0
        self.nz = 0

        self.nodes = np.empty(0, dtype=Node)

    def set_boundary_conditions(self, direction, bc):
        """Set boundary condition for a given direction."""
    
        # Normalize input BC to lowercase
        bc = str(bc).lower()
    
        valid_bcs = {"reflective", "zero_incoming", "zero_flux"}
        if bc not in valid_bcs:
            raise ValueError(f"bc must be one of {valid_bcs}")
    
        valid_dirs = {
            "west": "bc_west",
            "east": "bc_east",
            "north": "bc_north",
            "south": "bc_south",
            "top": "bc_top",
            "bottom": "bc_bottom",
        }
    
        direction = direction.lower()
    
        if direction not in valid_dirs:
            raise ValueError(f"Invalid direction '{direction}'. Valid directions: {list(valid_dirs.keys())}")
    
        setattr(self, valid_dirs[direction], bc)
    
    def final_setup(self):
        """final setup"""
        self.nz = int(np.sum(Core.div).item())
        self.ny = Planar.ny * Assembly.ny
        self.nx = Planar.nx * Assembly.nx
        nz, ny, nx = self.nz, self.ny, self.nx

        self.n = 0
        self.np = 0
        for div, planar in zip(Core.div, self.core.planars):
            pins_per_plane = sum(
                Assembly.nx * Assembly.ny
                for asm in planar.map.ravel()
                if asm is not None
            )
            self.n += int(pins_per_plane * div)
            if self.np == 0:
                self.np = pins_per_plane
            else:
                if (self.np != pins_per_plane): 
                    raise ValueError("Number of pins planar must be the same for all planars")
        
        z_edges = np.concatenate(([0], np.cumsum(Core.div)))
        y_edges = np.arange(0, ny + 1, Assembly.ny)
        x_edges = np.arange(0, nx + 1, Assembly.nx)

        delx = Assembly.xpitch / float(Assembly.nx)
        dely = Assembly.ypitch / float(Assembly.ny)
        
        xyz = np.full((nx, ny, nz), None, order='F')
        self.nodes = np.empty(self.n, dtype=Node)
        node_id = 0
        for k in range(nz):
            kk = find_idx(z_edges, k)
            planar = self.core.planars[kk]
    
            for j in range(ny):
                jj = find_idx(y_edges, j)
    
                for i in range(nx):
                    ii = find_idx(x_edges, i)
                    asm = planar.map[jj, ii]
                    if asm is None:
                        continue
    
                    node = Node()
                    node.delz = float(self.core.delta[kk] / self.core.div[kk])
                    node.vol  = delx*dely*node.delz
                    node.mat = asm.map[j % Assembly.ny, i % Assembly.nx]
                    self.nodes[node_id] = node
                    xyz[i, j, k] = node_id
    
                    node_id += 1
        
        node_id = 0
        for k in range(nz):
            kk = find_idx(z_edges, k)
            planar = self.core.planars[kk]
    
            for j in range(ny):
                jj = find_idx(y_edges, j)
    
                for i in range(nx):
                    ii = find_idx(x_edges, i)
                    asm = planar.map[jj, ii]
                    if asm is None:
                        continue

                    node = self.nodes[node_id]
                    node_id += 1

                    node.xp = None if i == nx-1 else xyz[i+1, j, k]
                    node.xm = None if i == 0    else xyz[i-1, j, k]
                    node.yp = None if j == ny-1 else xyz[i, j+1, k]
                    node.ym = None if j == 0    else xyz[i, j-1, k]
                    node.zp = None if k == nz-1 else xyz[i, j, k+1]
                    node.zm = None if k == 0    else xyz[i, j, k-1]
        
def to_array(name, value, dtype):
    """Convert input to numpy array with consistent error messages."""
    try:
        return np.asarray(value, dtype=dtype)
    except Exception:
        raise TypeError(f"{name} must be convertible to a numpy array of dtype {dtype}")
    
def find_idx(edges, x):
    if x > edges[-1]: raise ValueError("index is larger")
    return np.searchsorted(edges, x, side='right')-1
