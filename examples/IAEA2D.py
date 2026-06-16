import numpy as np

import oryx

oryx.set_number_groups(n_group=2)

C1 = oryx.Material("C1")
C1.set_transport_xs([0.222222, 0.833333])
C1.set_absorption_xs([0.010120, 0.080032])
C1.set_fission_xs([0.000000, 0.135000])
C1.set_production_xs([0.000000, 0.135000])
C1.set_spectrum([1.0, 0.0])
scat = np.array([[0.0000, 0.0200],
                 [0.0000, 0.0000]])
C1.set_scattering_xs(scat)

C2 = oryx.Material("C2")
C2.set_transport_xs([0.222222, 0.833333])
C2.set_absorption_xs([0.010120, 0.085032])
C2.set_fission_xs([0.000000, 0.135000])
C2.set_production_xs([0.000000, 0.135000])
C2.set_spectrum([1.0, 0.0])
scat = np.array([[0.0000, 0.0200],
                 [0.0000, 0.0000]])
C2.set_scattering_xs(scat)

C3 = oryx.Material("C3")
C3.set_transport_xs([0.222222, 0.833333])
C3.set_absorption_xs([0.010120, 0.130032])
C3.set_fission_xs([0.000000, 0.135000])
C3.set_production_xs([0.000000, 0.135000])
C3.set_spectrum([1.0, 0.0])
scat = np.array([[0.0000, 0.0200],
                 [0.0000, 0.0000]])
C3.set_scattering_xs(scat)

C4 = oryx.Material("C4")
C4.set_transport_xs([0.166667, 1.111111])
C4.set_absorption_xs([0.000160, 0.010024])
C4.set_fission_xs([0.000000, 0.000000])
C4.set_production_xs([0.000000, 0.000000])
C4.set_spectrum([1.0, 0.0])
scat = np.array([[0.0000, 0.0400],
                 [0.0000, 0.0000]])
C4.set_scattering_xs(scat)

A1 = oryx.Assembly(nx=20, ny=20, xpitch=20.0, ypitch=20.0)
A1.set_assembly([C1, C1, C1, C1, C1, C1, C1, C1, C1, C1, C1, C1, C1, C1, C1, C1, C1, C1, C1, C1,
                 C1, C1, C1, C1, C1, C1, C1, C1, C1, C1, C1, C1, C1, C1, C1, C1, C1, C1, C1, C1,
                 C1, C1, C1, C1, C1, C1, C1, C1, C1, C1, C1, C1, C1, C1, C1, C1, C1, C1, C1, C1,
                 C1, C1, C1, C1, C1, C1, C1, C1, C1, C1, C1, C1, C1, C1, C1, C1, C1, C1, C1, C1,
                 C1, C1, C1, C1, C1, C1, C1, C1, C1, C1, C1, C1, C1, C1, C1, C1, C1, C1, C1, C1,
                 C1, C1, C1, C1, C1, C1, C1, C1, C1, C1, C1, C1, C1, C1, C1, C1, C1, C1, C1, C1,
                 C1, C1, C1, C1, C1, C1, C1, C1, C1, C1, C1, C1, C1, C1, C1, C1, C1, C1, C1, C1,
                 C1, C1, C1, C1, C1, C1, C1, C1, C1, C1, C1, C1, C1, C1, C1, C1, C1, C1, C1, C1,
                 C1, C1, C1, C1, C1, C1, C1, C1, C1, C1, C1, C1, C1, C1, C1, C1, C1, C1, C1, C1,
                 C1, C1, C1, C1, C1, C1, C1, C1, C1, C1, C1, C1, C1, C1, C1, C1, C1, C1, C1, C1,
                 C1, C1, C1, C1, C1, C1, C1, C1, C1, C1, C1, C1, C1, C1, C1, C1, C1, C1, C1, C1,
                 C1, C1, C1, C1, C1, C1, C1, C1, C1, C1, C1, C1, C1, C1, C1, C1, C1, C1, C1, C1,
                 C1, C1, C1, C1, C1, C1, C1, C1, C1, C1, C1, C1, C1, C1, C1, C1, C1, C1, C1, C1,
                 C1, C1, C1, C1, C1, C1, C1, C1, C1, C1, C1, C1, C1, C1, C1, C1, C1, C1, C1, C1,
                 C1, C1, C1, C1, C1, C1, C1, C1, C1, C1, C1, C1, C1, C1, C1, C1, C1, C1, C1, C1,
                 C1, C1, C1, C1, C1, C1, C1, C1, C1, C1, C1, C1, C1, C1, C1, C1, C1, C1, C1, C1,
                 C1, C1, C1, C1, C1, C1, C1, C1, C1, C1, C1, C1, C1, C1, C1, C1, C1, C1, C1, C1,
                 C1, C1, C1, C1, C1, C1, C1, C1, C1, C1, C1, C1, C1, C1, C1, C1, C1, C1, C1, C1,
                 C1, C1, C1, C1, C1, C1, C1, C1, C1, C1, C1, C1, C1, C1, C1, C1, C1, C1, C1, C1,
                 C1, C1, C1, C1, C1, C1, C1, C1, C1, C1, C1, C1, C1, C1, C1, C1, C1, C1, C1, C1])

A2 = oryx.Assembly(nx=20, ny=20, xpitch=20.0, ypitch=20.0)
A2.set_assembly([C2, C2, C2, C2, C2, C2, C2, C2, C2, C2, C2, C2, C2, C2, C2, C2, C2, C2, C2, C2,
                 C2, C2, C2, C2, C2, C2, C2, C2, C2, C2, C2, C2, C2, C2, C2, C2, C2, C2, C2, C2,
                 C2, C2, C2, C2, C2, C2, C2, C2, C2, C2, C2, C2, C2, C2, C2, C2, C2, C2, C2, C2,
                 C2, C2, C2, C2, C2, C2, C2, C2, C2, C2, C2, C2, C2, C2, C2, C2, C2, C2, C2, C2,
                 C2, C2, C2, C2, C2, C2, C2, C2, C2, C2, C2, C2, C2, C2, C2, C2, C2, C2, C2, C2,
                 C2, C2, C2, C2, C2, C2, C2, C2, C2, C2, C2, C2, C2, C2, C2, C2, C2, C2, C2, C2,
                 C2, C2, C2, C2, C2, C2, C2, C2, C2, C2, C2, C2, C2, C2, C2, C2, C2, C2, C2, C2,
                 C2, C2, C2, C2, C2, C2, C2, C2, C2, C2, C2, C2, C2, C2, C2, C2, C2, C2, C2, C2,
                 C2, C2, C2, C2, C2, C2, C2, C2, C2, C2, C2, C2, C2, C2, C2, C2, C2, C2, C2, C2,
                 C2, C2, C2, C2, C2, C2, C2, C2, C2, C2, C2, C2, C2, C2, C2, C2, C2, C2, C2, C2,
                 C2, C2, C2, C2, C2, C2, C2, C2, C2, C2, C2, C2, C2, C2, C2, C2, C2, C2, C2, C2,
                 C2, C2, C2, C2, C2, C2, C2, C2, C2, C2, C2, C2, C2, C2, C2, C2, C2, C2, C2, C2,
                 C2, C2, C2, C2, C2, C2, C2, C2, C2, C2, C2, C2, C2, C2, C2, C2, C2, C2, C2, C2,
                 C2, C2, C2, C2, C2, C2, C2, C2, C2, C2, C2, C2, C2, C2, C2, C2, C2, C2, C2, C2,
                 C2, C2, C2, C2, C2, C2, C2, C2, C2, C2, C2, C2, C2, C2, C2, C2, C2, C2, C2, C2,
                 C2, C2, C2, C2, C2, C2, C2, C2, C2, C2, C2, C2, C2, C2, C2, C2, C2, C2, C2, C2,
                 C2, C2, C2, C2, C2, C2, C2, C2, C2, C2, C2, C2, C2, C2, C2, C2, C2, C2, C2, C2,
                 C2, C2, C2, C2, C2, C2, C2, C2, C2, C2, C2, C2, C2, C2, C2, C2, C2, C2, C2, C2,
                 C2, C2, C2, C2, C2, C2, C2, C2, C2, C2, C2, C2, C2, C2, C2, C2, C2, C2, C2, C2,
                 C2, C2, C2, C2, C2, C2, C2, C2, C2, C2, C2, C2, C2, C2, C2, C2, C2, C2, C2, C2])

A3 = oryx.Assembly(nx=20, ny=20, xpitch=20.0, ypitch=20.0)
A3.set_assembly([C3, C3, C3, C3, C3, C3, C3, C3, C3, C3, C3, C3, C3, C3, C3, C3, C3, C3, C3, C3,
                 C3, C3, C3, C3, C3, C3, C3, C3, C3, C3, C3, C3, C3, C3, C3, C3, C3, C3, C3, C3,
                 C3, C3, C3, C3, C3, C3, C3, C3, C3, C3, C3, C3, C3, C3, C3, C3, C3, C3, C3, C3,
                 C3, C3, C3, C3, C3, C3, C3, C3, C3, C3, C3, C3, C3, C3, C3, C3, C3, C3, C3, C3,
                 C3, C3, C3, C3, C3, C3, C3, C3, C3, C3, C3, C3, C3, C3, C3, C3, C3, C3, C3, C3,
                 C3, C3, C3, C3, C3, C3, C3, C3, C3, C3, C3, C3, C3, C3, C3, C3, C3, C3, C3, C3,
                 C3, C3, C3, C3, C3, C3, C3, C3, C3, C3, C3, C3, C3, C3, C3, C3, C3, C3, C3, C3,
                 C3, C3, C3, C3, C3, C3, C3, C3, C3, C3, C3, C3, C3, C3, C3, C3, C3, C3, C3, C3,
                 C3, C3, C3, C3, C3, C3, C3, C3, C3, C3, C3, C3, C3, C3, C3, C3, C3, C3, C3, C3,
                 C3, C3, C3, C3, C3, C3, C3, C3, C3, C3, C3, C3, C3, C3, C3, C3, C3, C3, C3, C3,
                 C3, C3, C3, C3, C3, C3, C3, C3, C3, C3, C3, C3, C3, C3, C3, C3, C3, C3, C3, C3,
                 C3, C3, C3, C3, C3, C3, C3, C3, C3, C3, C3, C3, C3, C3, C3, C3, C3, C3, C3, C3,
                 C3, C3, C3, C3, C3, C3, C3, C3, C3, C3, C3, C3, C3, C3, C3, C3, C3, C3, C3, C3,
                 C3, C3, C3, C3, C3, C3, C3, C3, C3, C3, C3, C3, C3, C3, C3, C3, C3, C3, C3, C3,
                 C3, C3, C3, C3, C3, C3, C3, C3, C3, C3, C3, C3, C3, C3, C3, C3, C3, C3, C3, C3,
                 C3, C3, C3, C3, C3, C3, C3, C3, C3, C3, C3, C3, C3, C3, C3, C3, C3, C3, C3, C3,
                 C3, C3, C3, C3, C3, C3, C3, C3, C3, C3, C3, C3, C3, C3, C3, C3, C3, C3, C3, C3,
                 C3, C3, C3, C3, C3, C3, C3, C3, C3, C3, C3, C3, C3, C3, C3, C3, C3, C3, C3, C3,
                 C3, C3, C3, C3, C3, C3, C3, C3, C3, C3, C3, C3, C3, C3, C3, C3, C3, C3, C3, C3,
                 C3, C3, C3, C3, C3, C3, C3, C3, C3, C3, C3, C3, C3, C3, C3, C3, C3, C3, C3, C3])

A4 = oryx.Assembly(nx=20, ny=20, xpitch=20.0, ypitch=20.0)
A4.set_assembly([C4, C4, C4, C4, C4, C4, C4, C4, C4, C4, C4, C4, C4, C4, C4, C4, C4, C4, C4, C4,
                 C4, C4, C4, C4, C4, C4, C4, C4, C4, C4, C4, C4, C4, C4, C4, C4, C4, C4, C4, C4,
                 C4, C4, C4, C4, C4, C4, C4, C4, C4, C4, C4, C4, C4, C4, C4, C4, C4, C4, C4, C4,
                 C4, C4, C4, C4, C4, C4, C4, C4, C4, C4, C4, C4, C4, C4, C4, C4, C4, C4, C4, C4,
                 C4, C4, C4, C4, C4, C4, C4, C4, C4, C4, C4, C4, C4, C4, C4, C4, C4, C4, C4, C4,
                 C4, C4, C4, C4, C4, C4, C4, C4, C4, C4, C4, C4, C4, C4, C4, C4, C4, C4, C4, C4,
                 C4, C4, C4, C4, C4, C4, C4, C4, C4, C4, C4, C4, C4, C4, C4, C4, C4, C4, C4, C4,
                 C4, C4, C4, C4, C4, C4, C4, C4, C4, C4, C4, C4, C4, C4, C4, C4, C4, C4, C4, C4,
                 C4, C4, C4, C4, C4, C4, C4, C4, C4, C4, C4, C4, C4, C4, C4, C4, C4, C4, C4, C4,
                 C4, C4, C4, C4, C4, C4, C4, C4, C4, C4, C4, C4, C4, C4, C4, C4, C4, C4, C4, C4,
                 C4, C4, C4, C4, C4, C4, C4, C4, C4, C4, C4, C4, C4, C4, C4, C4, C4, C4, C4, C4,
                 C4, C4, C4, C4, C4, C4, C4, C4, C4, C4, C4, C4, C4, C4, C4, C4, C4, C4, C4, C4,
                 C4, C4, C4, C4, C4, C4, C4, C4, C4, C4, C4, C4, C4, C4, C4, C4, C4, C4, C4, C4,
                 C4, C4, C4, C4, C4, C4, C4, C4, C4, C4, C4, C4, C4, C4, C4, C4, C4, C4, C4, C4,
                 C4, C4, C4, C4, C4, C4, C4, C4, C4, C4, C4, C4, C4, C4, C4, C4, C4, C4, C4, C4,
                 C4, C4, C4, C4, C4, C4, C4, C4, C4, C4, C4, C4, C4, C4, C4, C4, C4, C4, C4, C4,
                 C4, C4, C4, C4, C4, C4, C4, C4, C4, C4, C4, C4, C4, C4, C4, C4, C4, C4, C4, C4,
                 C4, C4, C4, C4, C4, C4, C4, C4, C4, C4, C4, C4, C4, C4, C4, C4, C4, C4, C4, C4,
                 C4, C4, C4, C4, C4, C4, C4, C4, C4, C4, C4, C4, C4, C4, C4, C4, C4, C4, C4, C4,
                 C4, C4, C4, C4, C4, C4, C4, C4, C4, C4, C4, C4, C4, C4, C4, C4, C4, C4, C4, C4])

P1 = oryx.Planar(nx=17, ny=17)
P1.set_planar([
None,  None,  None,  None,  None,  A4,   A4,  A4,   A4,   A4,   A4,   A4,   None,  None,  None,  None,  None,
None,  None,  None,  A4  ,  A4 ,   A4,   A1,  A1,   A1,   A1,   A1,   A4,   A4  ,  A4  ,  None,  None,  None,
None,  None,  A4  ,  A4  ,  A1 ,   A1,   A1,  A2,   A2,   A2,   A1,   A1,   A1  ,  A4  ,  A4  ,  None,  None,
None,  A4  ,  A4  ,  A1  ,  A1 ,   A2,   A2,  A2,   A2,   A2,   A2,   A2,   A1  ,  A1  ,  A4  ,  A4  ,  None,
None,  A4  ,  A1  ,  A1  ,  A3 ,   A2,   A2,  A2,   A3,   A2,   A2,   A2,   A3  ,  A1  ,  A1  ,  A4  ,  None,
A4  ,  A4  ,  A1  ,  A2  ,  A2 ,   A2,   A2,  A2,   A2,   A2,   A2,   A2,   A2  ,  A2  ,  A1  ,  A4  ,  A4,
A4  ,  A1  ,  A1  ,  A2  ,  A2 ,   A2,   A2,  A2,   A2,   A2,   A2,   A2,   A2  ,  A2  ,  A1  ,  A1  ,  A4,
A4  ,  A1  ,  A2  ,  A2  ,  A2 ,   A2,   A2,  A2,   A2,   A2,   A2,   A2,   A2  ,  A2  ,  A2  ,  A1  ,  A4,
A4  ,  A1  ,  A2  ,  A2  ,  A3 ,   A2,   A2,  A2,   A3,   A2,   A2,   A2,   A3  ,  A2  ,  A2  ,  A1  ,  A4,
A4  ,  A1  ,  A2  ,  A2  ,  A2 ,   A2,   A2,  A2,   A2,   A2,   A2,   A2,   A2  ,  A2  ,  A2  ,  A1  ,  A4,
A4  ,  A1  ,  A1  ,  A2  ,  A2 ,   A2,   A2,  A2,   A2,   A2,   A2,   A2,   A2  ,  A2  ,  A1  ,  A1  ,  A4,
A4  ,  A4  ,  A1  ,  A2  ,  A2 ,   A2,   A2,  A2,   A2,   A2,   A2,   A2,   A2  ,  A2  ,  A1  ,  A4  ,  A4,
None,  A4  ,  A1  ,  A1  ,  A3 ,   A2,   A2,  A2,   A3,   A2,   A2,   A2,   A3  ,  A1  ,  A1  ,  A4  ,  None,
None,  A4  ,  A4  ,  A1  ,  A1 ,   A2,   A2,  A2,   A2,   A2,   A2,   A2,   A1  ,  A1  ,  A4  ,  A4  ,  None,
None,  None,  A4  ,  A4  ,  A1 ,   A1,   A1,  A2,   A2,   A2,   A1,   A1,   A1  ,  A4  ,  A4  ,  None,  None,
None,  None,  None,  A4  ,  A4 ,   A4,   A1,  A1,   A1,   A1,   A1,   A4,   A4  ,  A4  ,  None,  None,  None,
None,  None,  None,  None,  None,  A4,   A4,  A4,   A4,   A4,   A4,   A4,   None,  None,  None,  None,  None
])

core = oryx.Core()
core.set_core([P1], 
              [1], 
              [1])

geom = oryx.Geometry(core)
geom.set_boundary_conditions('west',   'zero_incoming')
geom.set_boundary_conditions('east',   'zero_incoming')
geom.set_boundary_conditions('north',  'zero_incoming')
geom.set_boundary_conditions('south',  'zero_incoming')
geom.set_boundary_conditions('top',    'reflective')
geom.set_boundary_conditions('bottom', 'reflective')
oryx.set_geometry(geom)

oryx.run()


