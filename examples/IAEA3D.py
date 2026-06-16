import numpy as np

import oryx

oryx.set_number_groups(n_group=2)

C1 = oryx.Material("Inner Fuel")
C1.set_transport_xs([0.222222, 0.833333])
C1.set_absorption_xs([0.01, 0.08])
C1.set_fission_xs([0.000000, 0.135000])
C1.set_production_xs([0.000000, 0.135000])
C1.set_spectrum([1.0, 0.0])
scat = np.array([[0.1922, 0.0200],
                 [0.0000, 0.7533]])
C1.set_scattering_xs(scat)

C2 = oryx.Material("Outer Fuel")
C2.set_transport_xs([0.222222, 0.833333])
C2.set_absorption_xs([0.01, 0.085])
C2.set_fission_xs([0.000000, 0.135000])
C2.set_production_xs([0.000000, 0.135000])
C2.set_spectrum([1.0, 0.0])
scat = np.array([[0.1922, 0.0200],
                 [0.0000, 0.7483]])
C2.set_scattering_xs(scat)

C3 = oryx.Material("Inner Fuel + Control rods")
C3.set_transport_xs([0.222222, 0.833333])
C3.set_absorption_xs([0.01, 0.13])
C3.set_fission_xs([0.000000, 0.135000])
C3.set_production_xs([0.000000, 0.135000])
C3.set_spectrum([1.0, 0.0])
scat = np.array([[0.1922, 0.0200],
                 [0.0000, 0.7033]])
C3.set_scattering_xs(scat)

C4 = oryx.Material("Refelector")
C4.set_transport_xs([0.166667, 1.111111])
C4.set_absorption_xs([0.000, 0.01])
C4.set_fission_xs([0.000000, 0.000000])
C4.set_production_xs([0.000000, 0.000000])
C4.set_spectrum([1.0, 0.0])
scat = np.array([[0.1267, 0.0400],
                 [0.0000, 1.1011]])
C4.set_scattering_xs(scat)

C5 = oryx.Material("Refelector + Control Rods")
C5.set_transport_xs([0.166667, 1.111111])
C5.set_absorption_xs([0.000, 0.055])
C5.set_fission_xs([0.000000, 0.000000])
C5.set_production_xs([0.000000, 0.000000])
C5.set_spectrum([1.0, 0.0])
scat = np.array([[0.0000, 0.0400],
                 [0.0000, 0.0000]])
C5.set_scattering_xs(scat)

A1 = oryx.Assembly(nx=16, ny=16, xpitch=20.0, ypitch=20.0)
A1.set_assembly([C1, C1, C1, C1, C1, C1, C1, C1, C1, C1, C1, C1, C1, C1, C1, C1,
                 C1, C1, C1, C1, C1, C1, C1, C1, C1, C1, C1, C1, C1, C1, C1, C1,
                 C1, C1, C1, C1, C1, C1, C1, C1, C1, C1, C1, C1, C1, C1, C1, C1,
                 C1, C1, C1, C1, C1, C1, C1, C1, C1, C1, C1, C1, C1, C1, C1, C1,
                 C1, C1, C1, C1, C1, C1, C1, C1, C1, C1, C1, C1, C1, C1, C1, C1,
                 C1, C1, C1, C1, C1, C1, C1, C1, C1, C1, C1, C1, C1, C1, C1, C1,
                 C1, C1, C1, C1, C1, C1, C1, C1, C1, C1, C1, C1, C1, C1, C1, C1,
                 C1, C1, C1, C1, C1, C1, C1, C1, C1, C1, C1, C1, C1, C1, C1, C1,
                 C1, C1, C1, C1, C1, C1, C1, C1, C1, C1, C1, C1, C1, C1, C1, C1,
                 C1, C1, C1, C1, C1, C1, C1, C1, C1, C1, C1, C1, C1, C1, C1, C1,
                 C1, C1, C1, C1, C1, C1, C1, C1, C1, C1, C1, C1, C1, C1, C1, C1,
                 C1, C1, C1, C1, C1, C1, C1, C1, C1, C1, C1, C1, C1, C1, C1, C1,
                 C1, C1, C1, C1, C1, C1, C1, C1, C1, C1, C1, C1, C1, C1, C1, C1,
                 C1, C1, C1, C1, C1, C1, C1, C1, C1, C1, C1, C1, C1, C1, C1, C1,
                 C1, C1, C1, C1, C1, C1, C1, C1, C1, C1, C1, C1, C1, C1, C1, C1,
                 C1, C1, C1, C1, C1, C1, C1, C1, C1, C1, C1, C1, C1, C1, C1, C1])

A2 = oryx.Assembly(nx=16, ny=16, xpitch=20.0, ypitch=20.0)
A2.set_assembly([C2, C2, C2, C2, C2, C2, C2, C2, C2, C2, C2, C2, C2, C2, C2, C2,
                 C2, C2, C2, C2, C2, C2, C2, C2, C2, C2, C2, C2, C2, C2, C2, C2,
                 C2, C2, C2, C2, C2, C2, C2, C2, C2, C2, C2, C2, C2, C2, C2, C2,
                 C2, C2, C2, C2, C2, C2, C2, C2, C2, C2, C2, C2, C2, C2, C2, C2,
                 C2, C2, C2, C2, C2, C2, C2, C2, C2, C2, C2, C2, C2, C2, C2, C2,
                 C2, C2, C2, C2, C2, C2, C2, C2, C2, C2, C2, C2, C2, C2, C2, C2,
                 C2, C2, C2, C2, C2, C2, C2, C2, C2, C2, C2, C2, C2, C2, C2, C2,
                 C2, C2, C2, C2, C2, C2, C2, C2, C2, C2, C2, C2, C2, C2, C2, C2,
                 C2, C2, C2, C2, C2, C2, C2, C2, C2, C2, C2, C2, C2, C2, C2, C2,
                 C2, C2, C2, C2, C2, C2, C2, C2, C2, C2, C2, C2, C2, C2, C2, C2,
                 C2, C2, C2, C2, C2, C2, C2, C2, C2, C2, C2, C2, C2, C2, C2, C2,
                 C2, C2, C2, C2, C2, C2, C2, C2, C2, C2, C2, C2, C2, C2, C2, C2,
                 C2, C2, C2, C2, C2, C2, C2, C2, C2, C2, C2, C2, C2, C2, C2, C2,
                 C2, C2, C2, C2, C2, C2, C2, C2, C2, C2, C2, C2, C2, C2, C2, C2,
                 C2, C2, C2, C2, C2, C2, C2, C2, C2, C2, C2, C2, C2, C2, C2, C2,
                 C2, C2, C2, C2, C2, C2, C2, C2, C2, C2, C2, C2, C2, C2, C2, C2])

A3 = oryx.Assembly(nx=16, ny=16, xpitch=20.0, ypitch=20.0)
A3.set_assembly([C3, C3, C3, C3, C3, C3, C3, C3, C3, C3, C3, C3, C3, C3, C3, C3,
                 C3, C3, C3, C3, C3, C3, C3, C3, C3, C3, C3, C3, C3, C3, C3, C3,
                 C3, C3, C3, C3, C3, C3, C3, C3, C3, C3, C3, C3, C3, C3, C3, C3,
                 C3, C3, C3, C3, C3, C3, C3, C3, C3, C3, C3, C3, C3, C3, C3, C3,
                 C3, C3, C3, C3, C3, C3, C3, C3, C3, C3, C3, C3, C3, C3, C3, C3,
                 C3, C3, C3, C3, C3, C3, C3, C3, C3, C3, C3, C3, C3, C3, C3, C3,
                 C3, C3, C3, C3, C3, C3, C3, C3, C3, C3, C3, C3, C3, C3, C3, C3,
                 C3, C3, C3, C3, C3, C3, C3, C3, C3, C3, C3, C3, C3, C3, C3, C3,
                 C3, C3, C3, C3, C3, C3, C3, C3, C3, C3, C3, C3, C3, C3, C3, C3,
                 C3, C3, C3, C3, C3, C3, C3, C3, C3, C3, C3, C3, C3, C3, C3, C3,
                 C3, C3, C3, C3, C3, C3, C3, C3, C3, C3, C3, C3, C3, C3, C3, C3,
                 C3, C3, C3, C3, C3, C3, C3, C3, C3, C3, C3, C3, C3, C3, C3, C3,
                 C3, C3, C3, C3, C3, C3, C3, C3, C3, C3, C3, C3, C3, C3, C3, C3,
                 C3, C3, C3, C3, C3, C3, C3, C3, C3, C3, C3, C3, C3, C3, C3, C3,
                 C3, C3, C3, C3, C3, C3, C3, C3, C3, C3, C3, C3, C3, C3, C3, C3,
                 C3, C3, C3, C3, C3, C3, C3, C3, C3, C3, C3, C3, C3, C3, C3, C3])

A4 = oryx.Assembly(nx=16, ny=16, xpitch=20.0, ypitch=20.0)
A4.set_assembly([C4, C4, C4, C4, C4, C4, C4, C4, C4, C4, C4, C4, C4, C4, C4, C4,
                 C4, C4, C4, C4, C4, C4, C4, C4, C4, C4, C4, C4, C4, C4, C4, C4,
                 C4, C4, C4, C4, C4, C4, C4, C4, C4, C4, C4, C4, C4, C4, C4, C4,
                 C4, C4, C4, C4, C4, C4, C4, C4, C4, C4, C4, C4, C4, C4, C4, C4,
                 C4, C4, C4, C4, C4, C4, C4, C4, C4, C4, C4, C4, C4, C4, C4, C4,
                 C4, C4, C4, C4, C4, C4, C4, C4, C4, C4, C4, C4, C4, C4, C4, C4,
                 C4, C4, C4, C4, C4, C4, C4, C4, C4, C4, C4, C4, C4, C4, C4, C4,
                 C4, C4, C4, C4, C4, C4, C4, C4, C4, C4, C4, C4, C4, C4, C4, C4,
                 C4, C4, C4, C4, C4, C4, C4, C4, C4, C4, C4, C4, C4, C4, C4, C4,
                 C4, C4, C4, C4, C4, C4, C4, C4, C4, C4, C4, C4, C4, C4, C4, C4,
                 C4, C4, C4, C4, C4, C4, C4, C4, C4, C4, C4, C4, C4, C4, C4, C4,
                 C4, C4, C4, C4, C4, C4, C4, C4, C4, C4, C4, C4, C4, C4, C4, C4,
                 C4, C4, C4, C4, C4, C4, C4, C4, C4, C4, C4, C4, C4, C4, C4, C4,
                 C4, C4, C4, C4, C4, C4, C4, C4, C4, C4, C4, C4, C4, C4, C4, C4,
                 C4, C4, C4, C4, C4, C4, C4, C4, C4, C4, C4, C4, C4, C4, C4, C4,
                 C4, C4, C4, C4, C4, C4, C4, C4, C4, C4, C4, C4, C4, C4, C4, C4])

A5 = oryx.Assembly(nx=16, ny=16, xpitch=20.0, ypitch=20.0)
A5.set_assembly([C5, C5, C5, C5, C5, C5, C5, C5, C5, C5, C5, C5, C5, C5, C5, C5,
                 C5, C5, C5, C5, C5, C5, C5, C5, C5, C5, C5, C5, C5, C5, C5, C5,
                 C5, C5, C5, C5, C5, C5, C5, C5, C5, C5, C5, C5, C5, C5, C5, C5,
                 C5, C5, C5, C5, C5, C5, C5, C5, C5, C5, C5, C5, C5, C5, C5, C5,
                 C5, C5, C5, C5, C5, C5, C5, C5, C5, C5, C5, C5, C5, C5, C5, C5,
                 C5, C5, C5, C5, C5, C5, C5, C5, C5, C5, C5, C5, C5, C5, C5, C5,
                 C5, C5, C5, C5, C5, C5, C5, C5, C5, C5, C5, C5, C5, C5, C5, C5,
                 C5, C5, C5, C5, C5, C5, C5, C5, C5, C5, C5, C5, C5, C5, C5, C5,
                 C5, C5, C5, C5, C5, C5, C5, C5, C5, C5, C5, C5, C5, C5, C5, C5,
                 C5, C5, C5, C5, C5, C5, C5, C5, C5, C5, C5, C5, C5, C5, C5, C5,
                 C5, C5, C5, C5, C5, C5, C5, C5, C5, C5, C5, C5, C5, C5, C5, C5,
                 C5, C5, C5, C5, C5, C5, C5, C5, C5, C5, C5, C5, C5, C5, C5, C5,
                 C5, C5, C5, C5, C5, C5, C5, C5, C5, C5, C5, C5, C5, C5, C5, C5,
                 C5, C5, C5, C5, C5, C5, C5, C5, C5, C5, C5, C5, C5, C5, C5, C5,
                 C5, C5, C5, C5, C5, C5, C5, C5, C5, C5, C5, C5, C5, C5, C5, C5,
                 C5, C5, C5, C5, C5, C5, C5, C5, C5, C5, C5, C5, C5, C5, C5, C5])



P1 = oryx.Planar(nx=17, ny=17)
P1.set_planar([
None,  None,  None,  None,  None,  A4,  A4,  A4,  A4,  A4,  A4,  A4,  None,  None,  None,  None,  None,
None,  None,  None,  A4,    A4,    A4,  A4,  A4,  A4,  A4,  A4,  A4,  A4,    A4,    None,  None,  None,
None,  None,  A4,    A4,    A4,    A4,  A4,  A4,  A4,  A4,  A4,  A4,  A4,    A4,    A4,    None,  None,
None,  A4,    A4,    A4,    A4,    A4,  A4,  A4,  A4,  A4,  A4,  A4,  A4,    A4,    A4,    A4,    None,
None,  A4,    A4,    A4,    A4,    A4,  A4,  A4,  A4,  A4,  A4,  A4,  A4,    A4,    A4,    A4,    None,
A4,    A4,    A4,    A4,    A4,    A4,  A4,  A4,  A4,  A4,  A4,  A4,  A4,    A4,    A4,    A4,    A4,  
A4,    A4,    A4,    A4,    A4,    A4,  A4,  A4,  A4,  A4,  A4,  A4,  A4,    A4,    A4,    A4,    A4,  
A4,    A4,    A4,    A4,    A4,    A4,  A4,  A4,  A4,  A4,  A4,  A4,  A4,    A4,    A4,    A4,    A4,  
A4,    A4,    A4,    A4,    A4,    A4,  A4,  A4,  A4,  A4,  A4,  A4,  A4,    A4,    A4,    A4,    A4,  
A4,    A4,    A4,    A4,    A4,    A4,  A4,  A4,  A4,  A4,  A4,  A4,  A4,    A4,    A4,    A4,    A4,  
A4,    A4,    A4,    A4,    A4,    A4,  A4,  A4,  A4,  A4,  A4,  A4,  A4,    A4,    A4,    A4,    A4,  
A4,    A4,    A4,    A4,    A4,    A4,  A4,  A4,  A4,  A4,  A4,  A4,  A4,    A4,    A4,    A4,    A4,  
None,  A4,    A4,    A4,    A4,    A4,  A4,  A4,  A4,  A4,  A4,  A4,  A4,    A4,    A4,    A4,    None,
None,  A4,    A4,    A4,    A4,    A4,  A4,  A4,  A4,  A4,  A4,  A4,  A4,    A4,    A4,    A4,    None,
None,  None,  A4,    A4,    A4,    A4,  A4,  A4,  A4,  A4,  A4,  A4,  A4,    A4,    A4,    None,  None,
None,  None,  None,  A4,    A4,    A4,  A4,  A4,  A4,  A4,  A4,  A4,  A4,    A4,    None,  None,  None,
None,  None,  None,  None,  None,  A4,  A4,  A4,  A4,  A4,  A4,  A4,  None,  None,  None,  None,  None
])

P2 = oryx.Planar(nx=17, ny=17)
P2.set_planar([
None,  None,  None,  None,  None,  A4,  A4,  A4,  A4,  A4,  A4,  A4,  None,  None,  None,  None,  None,
None,  None,  None,  A4,    A4,    A4,  A1,  A1,  A1,  A1,  A1,  A4,  A4,    A4,    None,  None,  None,
None,  None,  A4,    A4,    A1,    A1,  A1,  A2,  A2,  A2,  A1,  A1,  A1,    A4,    A4,    None,  None,
None,  A4,    A4,    A1,    A1,    A2,  A2,  A2,  A2,  A2,  A2,  A2,  A1,    A1,    A4,    A4,    None,
None,  A4,    A1,    A1,    A3,    A2,  A2,  A2,  A3,  A2,  A2,  A2,  A3,    A1,    A1,    A4,    None,
A4,    A4,    A1,    A2,    A2,    A2,  A2,  A2,  A2,  A2,  A2,  A2,  A2,    A2,    A1,    A4,    A4,  
A4,    A1,    A1,    A2,    A2,    A2,  A2,  A2,  A2,  A2,  A2,  A2,  A2,    A2,    A1,    A1,    A4,  
A4,    A1,    A2,    A2,    A2,    A2,  A2,  A2,  A2,  A2,  A2,  A2,  A2,    A2,    A2,    A1,    A4,  
A4,    A1,    A2,    A2,    A3,    A2,  A2,  A2,  A3,  A2,  A2,  A2,  A3,    A2,    A2,    A1,    A4,  
A4,    A1,    A2,    A2,    A2,    A2,  A2,  A2,  A2,  A2,  A2,  A2,  A2,    A2,    A2,    A1,    A4,  
A4,    A1,    A1,    A2,    A2,    A2,  A2,  A2,  A2,  A2,  A2,  A2,  A2,    A2,    A1,    A1,    A4,  
A4,    A4,    A1,    A2,    A2,    A2,  A2,  A2,  A2,  A2,  A2,  A2,  A2,    A2,    A1,    A4,    A4,  
None,  A4,    A1,    A1,    A3,    A2,  A2,  A2,  A3,  A2,  A2,  A2,  A3,    A1,    A1,    A4,    None,
None,  A4,    A4,    A1,    A1,    A2,  A2,  A2,  A2,  A2,  A2,  A2,  A1,    A1,    A4,    A4,    None,
None,  None,  A4,    A4,    A1,    A1,  A1,  A2,  A2,  A2,  A1,  A1,  A1,    A4,    A4,    None,  None,
None,  None,  None,  A4,    A4,    A4,  A1,  A1,  A1,  A1,  A1,  A4,  A4,    A4,    None,  None,  None,
None,  None,  None,  None,  None,  A4,  A4,  A4,  A4,  A4,  A4,  A4,  None,  None,  None,  None,  None
])

P3 = oryx.Planar(nx=17, ny=17)
P3.set_planar([
None,  None,  None,  None,  None,  A4,  A4,  A4,  A4,  A4,  A4,  A4,  None,  None,  None,  None,  None,
None,  None,  None,  A4,    A4,    A4,  A1,  A1,  A1,  A1,  A1,  A4,  A4,    A4,    None,  None,  None,
None,  None,  A4,    A4,    A1,    A1,  A1,  A2,  A2,  A2,  A1,  A1,  A1,    A4,    A4,    None,  None,
None,  A4,    A4,    A1,    A1,    A2,  A2,  A2,  A2,  A2,  A2,  A2,  A1,    A1,    A4,    A4,    None,
None,  A4,    A1,    A1,    A3,    A2,  A2,  A2,  A3,  A2,  A2,  A2,  A3,    A1,    A1,    A4,    None,
A4,    A4,    A1,    A2,    A2,    A2,  A2,  A2,  A2,  A2,  A2,  A2,  A2,    A2,    A1,    A4,    A4,  
A4,    A1,    A1,    A2,    A2,    A2,  A3,  A2,  A2,  A2,  A3,  A2,  A2,    A2,    A1,    A1,    A4,  
A4,    A1,    A2,    A2,    A2,    A2,  A2,  A2,  A2,  A2,  A2,  A2,  A2,    A2,    A2,    A1,    A4,  
A4,    A1,    A2,    A2,    A3,    A2,  A2,  A2,  A3,  A2,  A2,  A2,  A3,    A2,    A2,    A1,    A4,  
A4,    A1,    A2,    A2,    A2,    A2,  A2,  A2,  A2,  A2,  A2,  A2,  A2,    A2,    A2,    A1,    A4,  
A4,    A1,    A1,    A2,    A2,    A2,  A3,  A2,  A2,  A2,  A3,  A2,  A2,    A2,    A1,    A1,    A4,  
A4,    A4,    A1,    A2,    A2,    A2,  A2,  A2,  A2,  A2,  A2,  A2,  A2,    A2,    A1,    A4,    A4,  
None,  A4,    A1,    A1,    A3,    A2,  A2,  A2,  A3,  A2,  A2,  A2,  A3,    A1,    A1,    A4,    None,
None,  A4,    A4,    A1,    A1,    A2,  A2,  A2,  A2,  A2,  A2,  A2,  A1,    A1,    A4,    A4,    None,
None,  None,  A4,    A4,    A1,    A1,  A1,  A2,  A2,  A2,  A1,  A1,  A1,    A4,    A4,    None,  None,
None,  None,  None,  A4,    A4,    A4,  A1,  A1,  A1,  A1,  A1,  A4,  A4,    A4,    None,  None,  None,
None,  None,  None,  None,  None,  A4,  A4,  A4,  A4,  A4,  A4,  A4,  None,  None,  None,  None,  None
])

P4 = oryx.Planar(nx=17, ny=17)
P4.set_planar([
None,  None,  None,  None,  None,  A4,  A4,  A4,  A4,  A4,  A4,  A4,  None,  None,  None,  None,  None,
None,  None,  None,  A4,    A4,    A4,  A4,  A4,  A4,  A4,  A4,  A4,  A4,    A4,    None,  None,  None,
None,  None,  A4,    A4,    A4,    A4,  A4,  A4,  A4,  A4,  A4,  A4,  A4,    A4,    A4,    None,  None,
None,  A4,    A4,    A4,    A4,    A4,  A4,  A4,  A4,  A4,  A4,  A4,  A4,    A4,    A4,    A4,    None,
None,  A4,    A4,    A4,    A5,    A4,  A4,  A4,  A5,  A4,  A4,  A4,  A5,    A4,    A4,    A4,    None,
A4,    A4,    A4,    A4,    A4,    A4,  A4,  A4,  A4,  A4,  A4,  A4,  A4,    A4,    A4,    A4,    A4,  
A4,    A4,    A4,    A4,    A4,    A4,  A5,  A4,  A4,  A4,  A5,  A4,  A4,    A4,    A4,    A4,    A4,  
A4,    A4,    A4,    A4,    A4,    A4,  A4,  A4,  A4,  A4,  A4,  A4,  A4,    A4,    A4,    A4,    A4,  
A4,    A4,    A4,    A4,    A5,    A4,  A4,  A4,  A5,  A4,  A4,  A4,  A5,    A4,    A4,    A4,    A4,  
A4,    A4,    A4,    A4,    A4,    A4,  A4,  A4,  A4,  A4,  A4,  A4,  A4,    A4,    A4,    A4,    A4,  
A4,    A4,    A4,    A4,    A4,    A4,  A5,  A4,  A4,  A4,  A5,  A4,  A4,    A4,    A4,    A4,    A4,  
A4,    A4,    A4,    A4,    A4,    A4,  A4,  A4,  A4,  A4,  A4,  A4,  A4,    A4,    A4,    A4,    A4,  
None,  A4,    A4,    A4,    A5,    A4,  A4,  A4,  A5,  A4,  A4,  A4,  A5,    A4,    A4,    A4,    None,
None,  A4,    A4,    A4,    A4,    A4,  A4,  A4,  A4,  A4,  A4,  A4,  A4,    A4,    A4,    A4,    None,
None,  None,  A4,    A4,    A4,    A4,  A4,  A4,  A4,  A4,  A4,  A4,  A4,    A4,    A4,    None,  None,
None,  None,  None,  A4,    A4,    A4,  A4,  A4,  A4,  A4,  A4,  A4,  A4,    A4,    None,  None,  None,
None,  None,  None,  None,  None,  A4,  A4,  A4,  A4,  A4,  A4,  A4,  None,  None,  None,  None,  None
])

core = oryx.Core()
core.set_core([P1, P2, P2, P2, P2, P2, P2, P2, P2, P2, P2, P2, P2, P2, P3, P3, P3, P4], 
              [20, 20, 20, 20, 20, 20, 20, 20, 20, 20, 20, 20, 20, 20, 20, 20, 20, 20], 
              [5 , 5 , 5 , 5 , 5 , 5 , 5 , 5 , 5 , 5 , 5 , 5 , 5 , 5 , 5 , 5 , 5 , 5 ])

geom = oryx.Geometry(core)
geom.set_boundary_conditions('west',   'zero_incoming')
geom.set_boundary_conditions('east',   'zero_incoming')
geom.set_boundary_conditions('north',  'zero_incoming')
geom.set_boundary_conditions('south',  'zero_incoming')
geom.set_boundary_conditions('top',    'zero_incoming')
geom.set_boundary_conditions('bottom', 'zero_incoming')
oryx.set_geometry(geom)

oryx.run()


