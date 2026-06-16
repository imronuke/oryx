import numpy as np

import oryx

oryx.set_number_groups(n_group=2)

f = oryx.Material("UO2")
f.set_transport_xs([0.2351, 0.8928])
f.set_absorption_xs([0.0021, 0.0221])
f.set_fission_xs([0.0054, 0.1043])
f.set_production_xs([0.0054, 0.1043])
f.set_spectrum([1.0, 0.0])
scat = np.array([[0.2093, 0.0174],
                 [0.0000, 0.8261]])
f.set_scattering_xs(scat)

c = oryx.Material("H2O")
c.set_transport_xs([0.2290, 1.1497])
c.set_absorption_xs([0.0001, 0.0021])
c.set_fission_xs([0.0, 0.0])
c.set_production_xs([0.0, 0.0])
c.set_spectrum([0.0, 0.0])
scat = np.array([[0.1995, 0.0290],
                 [0.0000, 1.1202]])
c.set_scattering_xs(scat)

aa = oryx.Assembly(nx=3, ny=3, xpitch=6.0, ypitch=6.0)
aa.set_assembly([f, f, f,
                 f, c, f,
                 f, f, f])
bb = oryx.Assembly(nx=3, ny=3, xpitch=6.0, ypitch=6.0)
bb.set_assembly([f, c, f,
                 c, c, c,
                 f, c, f])

p1 = oryx.Planar(nx=3, ny=3)
p1.set_planar([aa, aa, None,
               bb, bb, aa,
               bb, bb, aa])
p2 = oryx.Planar(nx=3, ny=3)
p2.set_planar([bb, bb, None,
               aa, aa, bb,
               aa, aa, bb])

core = oryx.Core()
core.set_core([p1, p2], 
              [1, 1], 
              [1, 1])

geom = oryx.Geometry(core)
geom.set_boundary_conditions('west',   'reflective')
geom.set_boundary_conditions('east',   'reflective')
geom.set_boundary_conditions('north',  'reflective')
geom.set_boundary_conditions('south',  'reflective')
geom.set_boundary_conditions('top',    'reflective')
geom.set_boundary_conditions('bottom', 'reflective')
oryx.set_geometry(geom)

oryx.run()


