import numpy as np

import oryx

oryx.set_number_groups(n_group=1)

f = oryx.Material("UO2")
f.set_transport_xs([0.9])
f.set_absorption_xs([0.02])
f.set_fission_xs([0.1])
f.set_production_xs([0.1])
f.set_spectrum([1.0])
scat = np.array([[0.8]])
f.set_scattering_xs(scat)

c = oryx.Material("H2O")
c.set_transport_xs([1.1])
c.set_absorption_xs([0.002])
c.set_fission_xs([0.0])
c.set_production_xs([0.0])
c.set_spectrum([1.0])
scat = np.array([[1.2]])
c.set_scattering_xs(scat)

aa = oryx.Assembly(nx=3, ny=3, xpitch=3.0, ypitch=3.0)
aa.set_assembly([f, f, f,
                 f, c, f,
                 f, f, f])

p1 = oryx.Planar(nx=1, ny=1)
p1.set_planar([aa])

core = oryx.Core()
core.set_core([p1, p1], 
              [1,  1], 
              [1,  1])

geom = oryx.Geometry(core)
geom.set_boundary_conditions('west',   'reflective')
geom.set_boundary_conditions('east',   'reflective')
geom.set_boundary_conditions('north',  'reflective')
geom.set_boundary_conditions('south',  'reflective')
geom.set_boundary_conditions('top',    'reflective')
geom.set_boundary_conditions('bottom', 'reflective')
oryx.set_geometry(geom)

oryx.run()


