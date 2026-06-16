import numpy as np

import oryx

oryx.set_number_groups(n_group=7)

AA = oryx.Material("MOX 4.3 w/o fuel cell (for MOX-1 FA)")
AA.set_transport_xs([1.1138e-01, 2.8877e-01, 4.5729e-01, 5.3274e-01, 9.0384e-01, 1.1005e+00, 1.7947e+00])
AA.set_absorption_xs([5.0426e-03, 2.1681e-03, 2.8977e-02, 8.1058e-02, 2.5755e-01, 1.9108e-01, 2.5788e-01])
AA.set_fission_xs([1.2518e-02, 1.4658e-03, 1.6839e-02, 1.8197e-02, 4.1095e-01, 3.0865e-01, 4.1538e-01])
AA.set_production_xs([1.2518e-02, 1.4658e-03, 1.6839e-02, 1.8197e-02, 4.1095e-01, 3.0865e-01, 4.1538e-01])
AA.set_spectrum([5.9252e-01, 4.0714e-01, 3.3193e-04, 0.0000e+00, 0.0000e+00, 0.0000e+00, 0.0000e+00])
AA.set_scattering_xs(np.array([
    [3.9251e-02, 6.6798e-02, 2.8760e-04, 0.0000e+00, 0.0000e+00, 0.0000e+00, 0.0000e+00],
    [0.0000e+00, 2.3494e-01, 5.1670e-02, 0.0000e+00, 0.0000e+00, 0.0000e+00, 0.0000e+00],
    [0.0000e+00, 0.0000e+00, 3.7056e-01, 4.8864e-02, 6.8762e-03, 1.2444e-03, 7.6826e-04],
    [0.0000e+00, 0.0000e+00, 0.0000e+00, 2.0922e-01, 2.0210e-01, 2.7888e-02, 1.2470e-02],
    [0.0000e+00, 0.0000e+00, 0.0000e+00, 5.6439e-03, 3.4805e-01, 2.2239e-01, 7.0212e-02],
    [0.0000e+00, 0.0000e+00, 0.0000e+00, 0.0000e+00, 1.4599e-01, 4.9989e-01, 2.6358e-01],
    [0.0000e+00, 0.0000e+00, 0.0000e+00, 0.0000e+00, 6.1529e-02, 4.2474e-01, 1.0505e+00],
]))

BB = oryx.Material("MOX 7.0 w/o fuel cell (for MOX-1 FA)")
BB.set_transport_xs([1.1163e-01, 2.8881e-01, 4.6268e-01, 5.5903e-01, 9.9936e-01, 1.2015e+00, 1.9380e+00])
BB.set_absorption_xs([5.3075e-03, 2.4501e-03, 3.3573e-02, 1.0444e-01, 3.4240e-01, 2.7238e-01, 3.4884e-01])
BB.set_fission_xs([1.3445e-02, 2.2704e-03, 2.5089e-02, 2.7384e-02, 5.5081e-01, 4.5755e-01, 5.9002e-01])
BB.set_production_xs([1.3445e-02, 2.2704e-03, 2.5089e-02, 2.7384e-02, 5.5081e-01, 4.5755e-01, 5.9002e-01])
BB.set_spectrum([5.9252e-01, 4.0714e-01, 3.3193e-04, 0.0000e+00, 0.0000e+00, 0.0000e+00, 0.0000e+00])
BB.set_scattering_xs(np.array([
    [3.9412e-02, 6.6619e-02, 2.8760e-04, 0.0000e+00, 0.0000e+00, 0.0000e+00, 0.0000e+00],
    [0.0000e+00, 2.3469e-01, 5.1670e-02, 0.0000e+00, 0.0000e+00, 0.0000e+00, 0.0000e+00],
    [0.0000e+00, 0.0000e+00, 3.7133e-01, 4.8882e-02, 6.8858e-03, 1.2461e-03, 7.6933e-04],
    [0.0000e+00, 0.0000e+00, 0.0000e+00, 2.1065e-01, 2.0326e-01, 2.8114e-02, 1.2571e-02],
    [0.0000e+00, 0.0000e+00, 0.0000e+00, 5.8525e-03, 3.4864e-01, 2.2952e-01, 7.2944e-02],
    [0.0000e+00, 0.0000e+00, 0.0000e+00, 0.0000e+00, 1.5016e-01, 5.0680e-01, 2.7211e-01],
    [0.0000e+00, 0.0000e+00, 0.0000e+00, 0.0000e+00, 6.4262e-02, 4.4121e-01, 1.0837e+00],
]))

CC = oryx.Material("MOX 8.7 w/o fuel cell (for MOX-1 FA)")
CC.set_transport_xs([1.1178e-01, 2.8883e-01, 4.6577e-01, 5.7307e-01, 1.0475e+00, 1.2570e+00, 2.0132e+00])
CC.set_absorption_xs([5.4742e-03, 2.6278e-03, 3.6189e-02, 1.1681e-01, 3.8466e-01, 3.1650e-01, 3.9524e-01])
CC.set_fission_xs([1.4028e-02, 2.7771e-03, 2.9855e-02, 3.2841e-02, 6.2003e-01, 5.3836e-01, 6.7909e-01])
CC.set_production_xs([1.4028e-02, 2.7771e-03, 2.9855e-02, 3.2841e-02, 6.2003e-01, 5.3836e-01, 6.7909e-01])
CC.set_spectrum([5.9252e-01, 4.0714e-01, 3.3193e-04, 0.0000e+00, 0.0000e+00, 0.0000e+00, 0.0000e+00])
CC.set_scattering_xs(np.array([
    [3.9513e-02, 6.6506e-02, 2.8760e-04, 0.0000e+00, 0.0000e+00, 0.0000e+00, 0.0000e+00],
    [0.0000e+00, 2.3454e-01, 5.1670e-02, 0.0000e+00, 0.0000e+00, 0.0000e+00, 0.0000e+00],
    [0.0000e+00, 0.0000e+00, 3.7178e-01, 4.8893e-02, 6.8913e-03, 1.2471e-03, 7.6995e-04],
    [0.0000e+00, 0.0000e+00, 0.0000e+00, 2.1148e-01, 2.0392e-01, 2.8238e-02, 1.2627e-02],
    [0.0000e+00, 0.0000e+00, 0.0000e+00, 5.9079e-03, 3.4886e-01, 2.3359e-01, 7.4441e-02],
    [0.0000e+00, 0.0000e+00, 0.0000e+00, 0.0000e+00, 1.5257e-01, 5.1082e-01, 2.7709e-01],
    [0.0000e+00, 0.0000e+00, 0.0000e+00, 0.0000e+00, 6.5764e-02, 4.5022e-01, 1.1020e+00],
]))

DD = oryx.Material("UO2 2.0 w/o fuel cell (for UOX-1 FA)")
DD.set_transport_xs([1.1111e-01, 2.8863e-01, 4.5098e-01, 4.5889e-01, 6.6863e-01, 9.5402e-01, 1.6043e+00])
DD.set_absorption_xs([4.7082e-03, 1.9361e-03, 2.3985e-02, 1.4122e-02, 4.3427e-02, 7.0252e-02, 1.3250e-01])
DD.set_fission_xs([1.1259e-02, 6.8735e-04, 7.7368e-03, 1.3847e-02, 6.0142e-02, 9.8688e-02, 1.8912e-01])
DD.set_production_xs([1.1259e-02, 6.8735e-04, 7.7368e-03, 1.3847e-02, 6.0142e-02, 9.8688e-02, 1.8912e-01])
DD.set_spectrum([5.9252e-01, 4.0714e-01, 3.3193e-04, 0.0000e+00, 0.0000e+00, 0.0000e+00, 0.0000e+00])
DD.set_scattering_xs(np.array([
    [3.8963e-02, 6.7156e-02, 2.8760e-04, 0.0000e+00, 0.0000e+00, 0.0000e+00, 0.0000e+00],
    [0.0000e+00, 2.3503e-01, 5.1665e-02, 0.0000e+00, 0.0000e+00, 0.0000e+00, 0.0000e+00],
    [0.0000e+00, 0.0000e+00, 3.6926e-01, 4.8857e-02, 6.8659e-03, 1.2425e-03, 7.6711e-04],
    [0.0000e+00, 0.0000e+00, 0.0000e+00, 2.0626e-01, 1.9899e-01, 2.7304e-02, 1.2209e-02],
    [0.0000e+00, 0.0000e+00, 0.0000e+00, 4.5242e-03, 3.4681e-01, 2.0922e-01, 6.4648e-02],
    [0.0000e+00, 0.0000e+00, 0.0000e+00, 0.0000e+00, 1.4040e-01, 4.9136e-01, 2.5200e-01],
    [0.0000e+00, 0.0000e+00, 0.0000e+00, 0.0000e+00, 5.8083e-02, 4.0400e-01, 1.0097e+00],
]))

EE = oryx.Material("UO2 3.3 w/o fuel cell (for UOX-2 FA)")
EE.set_transport_xs([1.1113e-01, 2.8844e-01, 4.5382e-01, 4.6398e-01, 6.8795e-01, 9.8919e-01, 1.6809e+00])
EE.set_absorption_xs([4.7825e-03, 2.0899e-03, 2.6690e-02, 1.8674e-02, 6.0669e-02, 9.8790e-02, 1.8302e-01])
EE.set_fission_xs([1.1458e-02, 1.0540e-03, 1.2300e-02, 2.2601e-02, 9.5993e-02, 1.5886e-01, 2.9556e-01])
EE.set_production_xs([1.1458e-02, 1.0540e-03, 1.2300e-02, 2.2601e-02, 9.5993e-02, 1.5886e-01, 2.9556e-01])
EE.set_spectrum([5.9252e-01, 4.0714e-01, 3.3193e-04, 0.0000e+00, 0.0000e+00, 0.0000e+00, 0.0000e+00])
EE.set_scattering_xs(np.array([
    [3.8934e-02, 6.7130e-02, 2.8760e-04, 0.0000e+00, 0.0000e+00, 0.0000e+00, 0.0000e+00],
    [0.0000e+00, 2.3469e-01, 5.1656e-02, 0.0000e+00, 0.0000e+00, 0.0000e+00, 0.0000e+00],
    [0.0000e+00, 0.0000e+00, 3.6938e-01, 4.8867e-02, 6.8715e-03, 1.2435e-03, 7.6773e-04],
    [0.0000e+00, 0.0000e+00, 0.0000e+00, 2.0656e-01, 1.9917e-01, 2.7343e-02, 1.2226e-02],
    [0.0000e+00, 0.0000e+00, 0.0000e+00, 4.7185e-03, 3.4811e-01, 2.0942e-01, 6.5028e-02],
    [0.0000e+00, 0.0000e+00, 0.0000e+00, 0.0000e+00, 1.4191e-01, 4.9404e-01, 2.5445e-01],
    [0.0000e+00, 0.0000e+00, 0.0000e+00, 0.0000e+00, 5.9420e-02, 4.1229e-01, 1.0262e+00],
]))

FF = oryx.Material("BA + 0.711 w/o UO2 fuel cell (for UOX-2 FA)")
FF.set_transport_xs([1.1169e-01, 2.8800e-01, 4.6751e-01, 5.1798e-01, 1.1197e+00, 1.9228e+00, 2.7912e+00])
FF.set_absorption_xs([4.0654e-03, 1.9608e-03, 3.8476e-02, 7.5614e-02, 4.4591e-01, 7.9017e-01, 7.9129e-01])
FF.set_fission_xs([9.4204e-03, 2.7952e-04, 2.4007e-03, 4.1753e-03, 1.0575e-02, 2.5478e-03, 1.1354e-03])
FF.set_production_xs([9.4204e-03, 2.7952e-04, 2.4007e-03, 4.1753e-03, 1.0575e-02, 2.5478e-03, 1.1354e-03])
FF.set_spectrum([5.9252e-01, 4.0714e-01, 3.3193e-04, 0.0000e+00, 0.0000e+00, 0.0000e+00, 0.0000e+00])
FF.set_scattering_xs(np.array([
    [3.9915e-02, 6.7414e-02, 2.9327e-04, 0.0000e+00, 0.0000e+00, 0.0000e+00, 0.0000e+00],
    [0.0000e+00, 2.3401e-01, 5.2027e-02, 0.0000e+00, 0.0000e+00, 0.0000e+00, 0.0000e+00],
    [0.0000e+00, 0.0000e+00, 3.7098e-01, 4.9128e-02, 6.9059e-03, 1.2497e-03, 7.7157e-04],
    [0.0000e+00, 0.0000e+00, 0.0000e+00, 1.9845e-01, 2.0345e-01, 2.7968e-02, 1.2506e-02],
    [0.0000e+00, 0.0000e+00, 0.0000e+00, 5.5070e-03, 3.5271e-01, 2.3885e-01, 7.6688e-02],
    [0.0000e+00, 0.0000e+00, 0.0000e+00, 0.0000e+00, 1.9120e-01, 5.8352e-01, 3.5787e-01],
    [0.0000e+00, 0.0000e+00, 0.0000e+00, 0.0000e+00, 8.5355e-02, 5.6700e-01, 1.3476e+00],
]))

GG = oryx.Material("BA + 0.711 w/o UO2 fuel cell (for MOX-1 FA)")
GG.set_transport_xs([1.1135e-01, 2.8789e-01, 4.6764e-01, 5.1829e-01, 1.1234e+00, 1.9219e+00, 2.7853e+00])
GG.set_absorption_xs([4.0273e-03, 1.9561e-03, 3.8551e-02, 7.6471e-02, 4.5049e-01, 7.8924e-01, 7.8508e-01])
GG.set_fission_xs([9.3211e-03, 2.7883e-04, 2.4056e-03, 4.2258e-03, 1.0686e-02, 2.5447e-03, 1.1261e-03])
GG.set_production_xs([9.3211e-03, 2.7883e-04, 2.4056e-03, 4.2258e-03, 1.0686e-02, 2.5447e-03, 1.1261e-03])
GG.set_spectrum([5.9252e-01, 4.0714e-01, 3.3193e-04, 0.0000e+00, 0.0000e+00, 0.0000e+00, 0.0000e+00])
GG.set_scattering_xs(np.array([
    [3.9498e-02, 6.7524e-02, 2.9517e-04, 0.0000e+00, 0.0000e+00, 0.0000e+00, 0.0000e+00],
    [0.0000e+00, 2.3383e-01, 5.2106e-02, 0.0000e+00, 0.0000e+00, 0.0000e+00, 0.0000e+00],
    [0.0000e+00, 0.0000e+00, 3.7110e-01, 4.9074e-02, 6.8978e-03, 1.2483e-03, 7.7067e-04],
    [0.0000e+00, 0.0000e+00, 0.0000e+00, 1.9939e-01, 2.0222e-01, 2.7785e-02, 1.2424e-02],
    [0.0000e+00, 0.0000e+00, 0.0000e+00, 5.5133e-03, 3.5277e-01, 2.3817e-01, 7.6457e-02],
    [0.0000e+00, 0.0000e+00, 0.0000e+00, 0.0000e+00, 1.9121e-01, 5.8354e-01, 3.5790e-01],
    [0.0000e+00, 0.0000e+00, 0.0000e+00, 0.0000e+00, 8.5369e-02, 5.6708e-01, 1.3477e+00],
]))

HH = oryx.Material("Control rod cell")
HH.set_transport_xs([1.2417e-01, 2.9921e-01, 5.7997e-01, 1.0581e+00, 1.3203e+00, 1.6301e+00, 2.2847e+00])
HH.set_absorption_xs([2.1420e-03, 7.3171e-03, 1.8247e-01, 6.2264e-01, 6.8385e-01, 6.9803e-01, 6.9590e-01])
HH.set_fission_xs([0.0000e+00, 0.0000e+00, 0.0000e+00, 0.0000e+00, 0.0000e+00, 0.0000e+00, 0.0000e+00])
HH.set_production_xs([0.0000e+00, 0.0000e+00, 0.0000e+00, 0.0000e+00, 0.0000e+00, 0.0000e+00, 0.0000e+00])
HH.set_spectrum([5.9252e-01, 4.0714e-01, 3.3193e-04, 0.0000e+00, 0.0000e+00, 0.0000e+00, 0.0000e+00])
HH.set_scattering_xs(np.array([
    [6.6192e-02, 5.5605e-02, 2.3375e-04, 0.0000e+00, 0.0000e+00, 0.0000e+00, 0.0000e+00],
    [0.0000e+00, 2.4847e-01, 4.3422e-02, 0.0000e+00, 0.0000e+00, 0.0000e+00, 0.0000e+00],
    [0.0000e+00, 0.0000e+00, 3.4829e-01, 4.1651e-02, 5.8453e-03, 1.0578e-03, 6.5308e-04],
    [0.0000e+00, 0.0000e+00, 0.0000e+00, 1.8079e-01, 2.1212e-01, 2.9405e-02, 1.3149e-02],
    [0.0000e+00, 0.0000e+00, 0.0000e+00, 4.3207e-03, 3.3083e-01, 2.2864e-01, 7.2648e-02],
    [0.0000e+00, 0.0000e+00, 0.0000e+00, 0.0000e+00, 1.4998e-01, 5.0303e-01, 2.7904e-01],
    [0.0000e+00, 0.0000e+00, 0.0000e+00, 0.0000e+00, 6.4771e-02, 4.3825e-01, 1.0858e+00],
]))

II = oryx.Material("Guide Tube cell")
II.set_transport_xs([8.1018e-02, 2.5058e-01, 4.1241e-01, 5.0583e-01, 8.0002e-01, 1.2160e+00, 2.1192e+00])
II.set_absorption_xs([4.4990e-04, 8.3907e-05, 1.1136e-03, 5.0242e-03, 1.1831e-02, 1.9920e-02, 3.6782e-02])
II.set_fission_xs([0.0000e+00, 0.0000e+00, 0.0000e+00, 0.0000e+00, 0.0000e+00, 0.0000e+00, 0.0000e+00])
II.set_production_xs([0.0000e+00, 0.0000e+00, 0.0000e+00, 0.0000e+00, 0.0000e+00, 0.0000e+00, 0.0000e+00])
II.set_spectrum([5.9252e-01, 4.0714e-01, 3.3193e-04, 0.0000e+00, 0.0000e+00, 0.0000e+00, 0.0000e+00])
II.set_scattering_xs(np.array([
    [2.0306e-03, 7.8066e-02, 4.7175e-04, 0.0000e+00, 0.0000e+00, 0.0000e+00, 0.0000e+00],
    [0.0000e+00, 1.6683e-01, 8.3663e-02, 0.0000e+00, 0.0000e+00, 0.0000e+00, 0.0000e+00],
    [0.0000e+00, 0.0000e+00, 3.1867e-01, 7.8186e-02, 1.1172e-02, 2.0218e-03, 1.2482e-03],
    [0.0000e+00, 0.0000e+00, 0.0000e+00, 1.2010e-01, 3.1617e-01, 4.4590e-02, 1.9939e-02],
    [0.0000e+00, 0.0000e+00, 0.0000e+00, 5.1202e-03, 3.5763e-01, 3.2098e-01, 1.0446e-01],
    [0.0000e+00, 0.0000e+00, 0.0000e+00, 0.0000e+00, 2.0384e-01, 6.0743e-01, 3.8478e-01],
    [0.0000e+00, 0.0000e+00, 0.0000e+00, 0.0000e+00, 8.9418e-02, 5.9240e-01, 1.4006e+00],
]))

JJ = oryx.Material("Baffle")
JJ.set_transport_xs([2.8203e-01, 4.0167e-01, 9.9137e-01, 8.9521e-01, 9.4509e-01, 1.0019e+00, 1.1187e+00])
JJ.set_absorption_xs([1.6422e-03, 6.7552e-04, 7.6252e-03, 3.4006e-02, 8.1811e-02, 1.3499e-01, 2.3782e-01])
JJ.set_fission_xs([0.0000e+00, 0.0000e+00, 0.0000e+00, 0.0000e+00, 0.0000e+00, 0.0000e+00, 0.0000e+00])
JJ.set_production_xs([0.0000e+00, 0.0000e+00, 0.0000e+00, 0.0000e+00, 0.0000e+00, 0.0000e+00, 0.0000e+00])
JJ.set_spectrum([5.9252e-01, 4.0714e-01, 3.3193e-04, 0.0000e+00, 0.0000e+00, 0.0000e+00, 0.0000e+00])
JJ.set_scattering_xs(np.array([
    [2.2896e-01, 5.1421e-02, 0.0000e+00, 0.0000e+00, 0.0000e+00, 0.0000e+00, 0.0000e+00],
    [0.0000e+00, 3.9802e-01, 2.9726e-03, 0.0000e+00, 0.0000e+00, 0.0000e+00, 0.0000e+00],
    [0.0000e+00, 0.0000e+00, 9.8056e-01, 3.1882e-03, 0.0000e+00, 0.0000e+00, 0.0000e+00],
    [0.0000e+00, 0.0000e+00, 0.0000e+00, 8.3882e-01, 2.2383e-02, 0.0000e+00, 0.0000e+00],
    [0.0000e+00, 0.0000e+00, 0.0000e+00, 6.0327e-03, 7.9668e-01, 6.0562e-02, 0.0000e+00],
    [0.0000e+00, 0.0000e+00, 0.0000e+00, 0.0000e+00, 5.4940e-02, 7.4869e-01, 6.3251e-02],
    [0.0000e+00, 0.0000e+00, 0.0000e+00, 0.0000e+00, 0.0000e+00, 1.1812e-01, 7.6275e-01],
]))

KK = oryx.Material("Reflector")
KK.set_transport_xs([7.5384e-02, 2.4872e-01, 4.2163e-01, 5.3183e-01, 9.0849e-01, 1.3205e+00, 2.3163e+00])
KK.set_absorption_xs([4.9929e-04, 1.5705e-05, 8.2969e-04, 5.4649e-03, 1.3821e-02, 2.1644e-02, 3.9881e-02])
KK.set_fission_xs([0.0000e+00, 0.0000e+00, 0.0000e+00, 0.0000e+00, 0.0000e+00, 0.0000e+00, 0.0000e+00])
KK.set_production_xs([0.0000e+00, 0.0000e+00, 0.0000e+00, 0.0000e+00, 0.0000e+00, 0.0000e+00, 0.0000e+00])
KK.set_spectrum([5.9252e-01, 4.0714e-01, 3.3193e-04, 0.0000e+00, 0.0000e+00, 0.0000e+00, 0.0000e+00])
KK.set_scattering_xs(np.array([
    [9.0791e-09, 7.4415e-02, 4.6886e-04, 0.0000e+00, 0.0000e+00, 0.0000e+00, 0.0000e+00],
    [0.0000e+00, 1.4898e-01, 9.9730e-02, 0.0000e+00, 0.0000e+00, 0.0000e+00, 0.0000e+00],
    [0.0000e+00, 0.0000e+00, 2.9026e-01, 1.1014e-01, 1.5751e-02, 2.8683e-03, 1.7862e-03],
    [0.0000e+00, 0.0000e+00, 0.0000e+00, 9.9991e-02, 3.5409e-01, 4.9958e-02, 2.2326e-02],
    [0.0000e+00, 0.0000e+00, 0.0000e+00, 2.3861e-03, 3.2802e-01, 4.2845e-01, 1.3581e-01],
    [0.0000e+00, 0.0000e+00, 0.0000e+00, 0.0000e+00, 2.1673e-01, 6.4948e-01, 4.3269e-01],
    [0.0000e+00, 0.0000e+00, 0.0000e+00, 0.0000e+00, 9.8237e-02, 6.4545e-01, 1.5327e+00],
]))

UOX1 = oryx.Assembly(nx=17, ny=17, xpitch=21.42, ypitch=21.42)
UOX1.set_assembly([
    DD, DD, DD, DD, DD, DD, DD, DD, DD, DD, DD, DD, DD, DD, DD, DD, DD,
    DD, DD, DD, DD, DD, DD, DD, DD, DD, DD, DD, DD, DD, DD, DD, DD, DD,
    DD, DD, DD, DD, DD, II, DD, DD, II, DD, DD, II, DD, DD, DD, DD, DD,
    DD, DD, DD, II, DD, DD, DD, DD, DD, DD, DD, DD, DD, II, DD, DD, DD,
    DD, DD, DD, DD, DD, DD, DD, DD, DD, DD, DD, DD, DD, DD, DD, DD, DD,
    DD, DD, II, DD, DD, II, DD, DD, II, DD, DD, II, DD, DD, II, DD, DD,
    DD, DD, DD, DD, DD, DD, DD, DD, DD, DD, DD, DD, DD, DD, DD, DD, DD,
    DD, DD, DD, DD, DD, DD, DD, DD, DD, DD, DD, DD, DD, DD, DD, DD, DD,
    DD, DD, II, DD, DD, II, DD, DD, II, DD, DD, II, DD, DD, II, DD, DD,
    DD, DD, DD, DD, DD, DD, DD, DD, DD, DD, DD, DD, DD, DD, DD, DD, DD,
    DD, DD, DD, DD, DD, DD, DD, DD, DD, DD, DD, DD, DD, DD, DD, DD, DD,
    DD, DD, II, DD, DD, II, DD, DD, II, DD, DD, II, DD, DD, II, DD, DD,
    DD, DD, DD, DD, DD, DD, DD, DD, DD, DD, DD, DD, DD, DD, DD, DD, DD,
    DD, DD, DD, II, DD, DD, DD, DD, DD, DD, DD, DD, DD, II, DD, DD, DD,
    DD, DD, DD, DD, DD, II, DD, DD, II, DD, DD, II, DD, DD, DD, DD, DD,
    DD, DD, DD, DD, DD, DD, DD, DD, DD, DD, DD, DD, DD, DD, DD, DD, DD,
    DD, DD, DD, DD, DD, DD, DD, DD, DD, DD, DD, DD, DD, DD, DD, DD, DD 
])

UOX2 = oryx.Assembly(nx=17, ny=17, xpitch=21.42, ypitch=21.42)
UOX2.set_assembly([
    EE, EE, EE, EE, EE, EE, EE, EE, EE, EE, EE, EE, EE, EE, EE, EE, EE,
    EE, EE, EE, EE, EE, EE, EE, EE, EE, EE, EE, EE, EE, EE, EE, EE, EE,
    EE, EE, EE, EE, EE, II, EE, EE, II, EE, EE, II, EE, EE, EE, EE, EE,
    EE, EE, EE, II, EE, EE, EE, EE, EE, EE, EE, EE, EE, II, EE, EE, EE,
    EE, EE, EE, EE, EE, EE, EE, EE, EE, EE, EE, EE, EE, EE, EE, EE, EE,
    EE, EE, II, EE, EE, II, EE, EE, II, EE, EE, II, EE, EE, II, EE, EE,
    EE, EE, EE, EE, EE, EE, EE, EE, EE, EE, EE, EE, EE, EE, EE, EE, EE,
    EE, EE, EE, EE, EE, EE, EE, EE, EE, EE, EE, EE, EE, EE, EE, EE, EE,
    EE, EE, II, EE, EE, II, EE, EE, II, EE, EE, II, EE, EE, II, EE, EE,
    EE, EE, EE, EE, EE, EE, EE, EE, EE, EE, EE, EE, EE, EE, EE, EE, EE,
    EE, EE, EE, EE, EE, EE, EE, EE, EE, EE, EE, EE, EE, EE, EE, EE, EE,
    EE, EE, II, EE, EE, II, EE, EE, II, EE, EE, II, EE, EE, II, EE, EE,
    EE, EE, EE, EE, EE, EE, EE, EE, EE, EE, EE, EE, EE, EE, EE, EE, EE,
    EE, EE, EE, II, EE, EE, EE, EE, EE, EE, EE, EE, EE, II, EE, EE, EE,
    EE, EE, EE, EE, EE, II, EE, EE, II, EE, EE, II, EE, EE, EE, EE, EE,
    EE, EE, EE, EE, EE, EE, EE, EE, EE, EE, EE, EE, EE, EE, EE, EE, EE,
    EE, EE, EE, EE, EE, EE, EE, EE, EE, EE, EE, EE, EE, EE, EE, EE, EE 
])

UOXB = oryx.Assembly(nx=17, ny=17, xpitch=21.42, ypitch=21.42)
UOXB.set_assembly([
    EE, EE, EE, EE, EE, EE, EE, EE, EE, EE, EE, EE, EE, EE, EE, EE, EE,
    EE, EE, EE, EE, EE, EE, EE, EE, EE, EE, EE, EE, EE, EE, EE, EE, EE,
    EE, EE, EE, EE, EE, II, FF, EE, II, EE, FF, II, EE, EE, EE, EE, EE,
    EE, EE, EE, II, EE, EE, EE, EE, EE, EE, EE, EE, EE, II, EE, EE, EE,
    EE, EE, EE, EE, FF, EE, EE, EE, EE, EE, EE, EE, FF, EE, EE, EE, EE,
    EE, EE, II, EE, EE, II, EE, EE, II, EE, EE, II, EE, EE, II, EE, EE,
    EE, EE, FF, EE, EE, EE, FF, EE, EE, EE, FF, EE, EE, EE, FF, EE, EE,
    EE, EE, EE, EE, EE, EE, EE, EE, EE, EE, EE, EE, EE, EE, EE, EE, EE,
    EE, EE, II, EE, EE, II, EE, EE, II, EE, EE, II, EE, EE, II, EE, EE,
    EE, EE, EE, EE, EE, EE, EE, EE, EE, EE, EE, EE, EE, EE, EE, EE, EE,
    EE, EE, FF, EE, EE, EE, FF, EE, EE, EE, FF, EE, EE, EE, FF, EE, EE,
    EE, EE, II, EE, EE, II, EE, EE, II, EE, EE, II, EE, EE, II, EE, EE,
    EE, EE, EE, EE, FF, EE, EE, EE, EE, EE, EE, EE, FF, EE, EE, EE, EE,
    EE, EE, EE, II, EE, EE, EE, EE, EE, EE, EE, EE, EE, II, EE, EE, EE,
    EE, EE, EE, EE, EE, II, FF, EE, II, EE, FF, II, EE, EE, EE, EE, EE,
    EE, EE, EE, EE, EE, EE, EE, EE, EE, EE, EE, EE, EE, EE, EE, EE, EE,
    EE, EE, EE, EE, EE, EE, EE, EE, EE, EE, EE, EE, EE, EE, EE, EE, EE 
])

MOX1 = oryx.Assembly(nx=17, ny=17, xpitch=21.42, ypitch=21.42)
MOX1.set_assembly([
    AA, AA, AA, AA, AA, AA, AA, AA, AA, AA, AA, AA, AA, AA, AA, AA, AA,
    AA, AA, BB, BB, BB, BB, BB, BB, BB, BB, BB, BB, BB, BB, BB, AA, AA,
    AA, BB, BB, BB, BB, II, BB, BB, II, BB, BB, II, BB, BB, BB, BB, AA,
    AA, BB, BB, II, CC, CC, CC, CC, CC, CC, CC, CC, CC, II, BB, BB, AA,
    AA, BB, BB, CC, CC, CC, CC, CC, CC, CC, CC, CC, CC, CC, BB, BB, AA,
    AA, BB, II, CC, CC, II, CC, CC, II, CC, CC, II, CC, CC, II, BB, AA,
    AA, BB, BB, CC, CC, CC, CC, CC, CC, CC, CC, CC, CC, CC, BB, BB, AA,
    AA, BB, BB, CC, CC, CC, CC, CC, CC, CC, CC, CC, CC, CC, BB, BB, AA,
    AA, BB, II, CC, CC, II, CC, CC, II, CC, CC, II, CC, CC, II, BB, AA,
    AA, BB, BB, CC, CC, CC, CC, CC, CC, CC, CC, CC, CC, CC, BB, BB, AA,
    AA, BB, BB, CC, CC, CC, CC, CC, CC, CC, CC, CC, CC, CC, BB, BB, AA,
    AA, BB, II, CC, CC, II, CC, CC, II, CC, CC, II, CC, CC, II, BB, AA,
    AA, BB, BB, CC, CC, CC, CC, CC, CC, CC, CC, CC, CC, CC, BB, BB, AA,
    AA, BB, BB, II, CC, CC, CC, CC, CC, CC, CC, CC, CC, II, BB, BB, AA,
    AA, BB, BB, BB, BB, II, BB, BB, II, BB, BB, II, BB, BB, BB, BB, AA,
    AA, AA, BB, BB, BB, BB, BB, BB, BB, BB, BB, BB, BB, BB, BB, AA, AA,
    AA, AA, AA, AA, AA, AA, AA, AA, AA, AA, AA, AA, AA, AA, AA, AA, AA 
])

MOXB = oryx.Assembly(nx=17, ny=17, xpitch=21.42, ypitch=21.42)
MOXB.set_assembly([
    AA, AA, AA, AA, AA, AA, AA, AA, AA, AA, AA, AA, AA, AA, AA, AA, AA,
    AA, AA, BB, BB, BB, BB, BB, BB, BB, BB, BB, BB, BB, BB, BB, AA, AA,
    AA, BB, BB, BB, BB, II, BB, BB, II, BB, BB, II, BB, BB, BB, BB, AA,
    AA, BB, BB, II, CC, CC, CC, CC, CC, CC, CC, CC, CC, II, BB, BB, AA,
    AA, BB, BB, CC, GG, CC, CC, CC, CC, CC, CC, CC, GG, CC, BB, BB, AA,
    AA, BB, II, CC, CC, II, CC, CC, II, CC, CC, II, CC, CC, II, BB, AA,
    AA, BB, BB, CC, CC, CC, GG, CC, CC, CC, GG, CC, CC, CC, BB, BB, AA,
    AA, BB, BB, CC, CC, CC, CC, CC, CC, CC, CC, CC, CC, CC, BB, BB, AA,
    AA, BB, II, CC, CC, II, CC, CC, II, CC, CC, II, CC, CC, II, BB, AA,
    AA, BB, BB, CC, CC, CC, CC, CC, CC, CC, CC, CC, CC, CC, BB, BB, AA,
    AA, BB, BB, CC, CC, CC, GG, CC, CC, CC, GG, CC, CC, CC, BB, BB, AA,
    AA, BB, II, CC, CC, II, CC, CC, II, CC, CC, II, CC, CC, II, BB, AA,
    AA, BB, BB, CC, GG, CC, CC, CC, CC, CC, CC, CC, GG, CC, BB, BB, AA,
    AA, BB, BB, II, CC, CC, CC, CC, CC, CC, CC, CC, CC, II, BB, BB, AA,
    AA, BB, BB, BB, BB, II, BB, BB, II, BB, BB, II, BB, BB, BB, BB, AA,
    AA, AA, BB, BB, BB, BB, BB, BB, BB, BB, BB, BB, BB, BB, BB, AA, AA,
    AA, AA, AA, AA, AA, AA, AA, AA, AA, AA, AA, AA, AA, AA, AA, AA, AA 
])

REFF = oryx.Assembly(nx=17, ny=17, xpitch=21.42, ypitch=21.42)
REFF.set_assembly([
    KK, KK, KK, KK, KK, KK, KK, KK, KK, KK, KK, KK, KK, KK, KK, KK, KK,
    KK, KK, KK, KK, KK, KK, KK, KK, KK, KK, KK, KK, KK, KK, KK, KK, KK,
    KK, KK, KK, KK, KK, KK, KK, KK, KK, KK, KK, KK, KK, KK, KK, KK, KK,
    KK, KK, KK, KK, KK, KK, KK, KK, KK, KK, KK, KK, KK, KK, KK, KK, KK,
    KK, KK, KK, KK, KK, KK, KK, KK, KK, KK, KK, KK, KK, KK, KK, KK, KK,
    KK, KK, KK, KK, KK, KK, KK, KK, KK, KK, KK, KK, KK, KK, KK, KK, KK,
    KK, KK, KK, KK, KK, KK, KK, KK, KK, KK, KK, KK, KK, KK, KK, KK, KK,
    KK, KK, KK, KK, KK, KK, KK, KK, KK, KK, KK, KK, KK, KK, KK, KK, KK,
    KK, KK, KK, KK, KK, KK, KK, KK, KK, KK, KK, KK, KK, KK, KK, KK, KK,
    KK, KK, KK, KK, KK, KK, KK, KK, KK, KK, KK, KK, KK, KK, KK, KK, KK,
    KK, KK, KK, KK, KK, KK, KK, KK, KK, KK, KK, KK, KK, KK, KK, KK, KK,
    KK, KK, KK, KK, KK, KK, KK, KK, KK, KK, KK, KK, KK, KK, KK, KK, KK,
    KK, KK, KK, KK, KK, KK, KK, KK, KK, KK, KK, KK, KK, KK, KK, KK, KK,
    KK, KK, KK, KK, KK, KK, KK, KK, KK, KK, KK, KK, KK, KK, KK, KK, KK,
    KK, KK, KK, KK, KK, KK, KK, KK, KK, KK, KK, KK, KK, KK, KK, KK, KK,
    KK, KK, KK, KK, KK, KK, KK, KK, KK, KK, KK, KK, KK, KK, KK, KK, KK,
    KK, KK, KK, KK, KK, KK, KK, KK, KK, KK, KK, KK, KK, KK, KK, KK, KK 
])

REFL = oryx.Assembly(nx=17, ny=17, xpitch=21.42, ypitch=21.42)
REFL.set_assembly([
    JJ, JJ, KK, KK, KK, KK, KK, KK, KK, KK, KK, KK, KK, KK, KK, KK, KK,
    JJ, JJ, KK, KK, KK, KK, KK, KK, KK, KK, KK, KK, KK, KK, KK, KK, KK,
    JJ, JJ, KK, KK, KK, KK, KK, KK, KK, KK, KK, KK, KK, KK, KK, KK, KK,
    JJ, JJ, KK, KK, KK, KK, KK, KK, KK, KK, KK, KK, KK, KK, KK, KK, KK,
    JJ, JJ, KK, KK, KK, KK, KK, KK, KK, KK, KK, KK, KK, KK, KK, KK, KK,
    JJ, JJ, KK, KK, KK, KK, KK, KK, KK, KK, KK, KK, KK, KK, KK, KK, KK,
    JJ, JJ, KK, KK, KK, KK, KK, KK, KK, KK, KK, KK, KK, KK, KK, KK, KK,
    JJ, JJ, KK, KK, KK, KK, KK, KK, KK, KK, KK, KK, KK, KK, KK, KK, KK,
    JJ, JJ, KK, KK, KK, KK, KK, KK, KK, KK, KK, KK, KK, KK, KK, KK, KK,
    JJ, JJ, KK, KK, KK, KK, KK, KK, KK, KK, KK, KK, KK, KK, KK, KK, KK,
    JJ, JJ, KK, KK, KK, KK, KK, KK, KK, KK, KK, KK, KK, KK, KK, KK, KK,
    JJ, JJ, KK, KK, KK, KK, KK, KK, KK, KK, KK, KK, KK, KK, KK, KK, KK,
    JJ, JJ, KK, KK, KK, KK, KK, KK, KK, KK, KK, KK, KK, KK, KK, KK, KK,
    JJ, JJ, KK, KK, KK, KK, KK, KK, KK, KK, KK, KK, KK, KK, KK, KK, KK,
    JJ, JJ, KK, KK, KK, KK, KK, KK, KK, KK, KK, KK, KK, KK, KK, KK, KK,
    JJ, JJ, KK, KK, KK, KK, KK, KK, KK, KK, KK, KK, KK, KK, KK, KK, KK,
    JJ, JJ, KK, KK, KK, KK, KK, KK, KK, KK, KK, KK, KK, KK, KK, KK, KK 
])

REFB = oryx.Assembly(nx=17, ny=17, xpitch=21.42, ypitch=21.42)
REFB.set_assembly([
    KK, KK, KK, KK, KK, KK, KK, KK, KK, KK, KK, KK, KK, KK, KK, KK, KK,
    KK, KK, KK, KK, KK, KK, KK, KK, KK, KK, KK, KK, KK, KK, KK, KK, KK,
    KK, KK, KK, KK, KK, KK, KK, KK, KK, KK, KK, KK, KK, KK, KK, KK, KK,
    KK, KK, KK, KK, KK, KK, KK, KK, KK, KK, KK, KK, KK, KK, KK, KK, KK,
    KK, KK, KK, KK, KK, KK, KK, KK, KK, KK, KK, KK, KK, KK, KK, KK, KK,
    KK, KK, KK, KK, KK, KK, KK, KK, KK, KK, KK, KK, KK, KK, KK, KK, KK,
    KK, KK, KK, KK, KK, KK, KK, KK, KK, KK, KK, KK, KK, KK, KK, KK, KK,
    KK, KK, KK, KK, KK, KK, KK, KK, KK, KK, KK, KK, KK, KK, KK, KK, KK,
    KK, KK, KK, KK, KK, KK, KK, KK, KK, KK, KK, KK, KK, KK, KK, KK, KK,
    KK, KK, KK, KK, KK, KK, KK, KK, KK, KK, KK, KK, KK, KK, KK, KK, KK,
    KK, KK, KK, KK, KK, KK, KK, KK, KK, KK, KK, KK, KK, KK, KK, KK, KK,
    KK, KK, KK, KK, KK, KK, KK, KK, KK, KK, KK, KK, KK, KK, KK, KK, KK,
    KK, KK, KK, KK, KK, KK, KK, KK, KK, KK, KK, KK, KK, KK, KK, KK, KK,
    KK, KK, KK, KK, KK, KK, KK, KK, KK, KK, KK, KK, KK, KK, KK, KK, KK,
    KK, KK, KK, KK, KK, KK, KK, KK, KK, KK, KK, KK, KK, KK, KK, KK, KK,
    JJ, JJ, JJ, JJ, JJ, JJ, JJ, JJ, JJ, JJ, JJ, JJ, JJ, JJ, JJ, JJ, JJ,
    JJ, JJ, JJ, JJ, JJ, JJ, JJ, JJ, JJ, JJ, JJ, JJ, JJ, JJ, JJ, JJ, JJ 
])

REFC = oryx.Assembly(nx=17, ny=17, xpitch=21.42, ypitch=21.42)
REFC.set_assembly([
    KK, KK, KK, KK, KK, KK, KK, KK, KK, KK, KK, KK, KK, KK, KK, KK, KK,
    KK, KK, KK, KK, KK, KK, KK, KK, KK, KK, KK, KK, KK, KK, KK, KK, KK,
    KK, KK, KK, KK, KK, KK, KK, KK, KK, KK, KK, KK, KK, KK, KK, KK, KK,
    KK, KK, KK, KK, KK, KK, KK, KK, KK, KK, KK, KK, KK, KK, KK, KK, KK,
    KK, KK, KK, KK, KK, KK, KK, KK, KK, KK, KK, KK, KK, KK, KK, KK, KK,
    KK, KK, KK, KK, KK, KK, KK, KK, KK, KK, KK, KK, KK, KK, KK, KK, KK,
    KK, KK, KK, KK, KK, KK, KK, KK, KK, KK, KK, KK, KK, KK, KK, KK, KK,
    KK, KK, KK, KK, KK, KK, KK, KK, KK, KK, KK, KK, KK, KK, KK, KK, KK,
    KK, KK, KK, KK, KK, KK, KK, KK, KK, KK, KK, KK, KK, KK, KK, KK, KK,
    KK, KK, KK, KK, KK, KK, KK, KK, KK, KK, KK, KK, KK, KK, KK, KK, KK,
    KK, KK, KK, KK, KK, KK, KK, KK, KK, KK, KK, KK, KK, KK, KK, KK, KK,
    KK, KK, KK, KK, KK, KK, KK, KK, KK, KK, KK, KK, KK, KK, KK, KK, KK,
    KK, KK, KK, KK, KK, KK, KK, KK, KK, KK, KK, KK, KK, KK, KK, KK, KK,
    KK, KK, KK, KK, KK, KK, KK, KK, KK, KK, KK, KK, KK, KK, KK, KK, KK,
    KK, KK, KK, KK, KK, KK, KK, KK, KK, KK, KK, KK, KK, KK, KK, KK, KK,
    JJ, JJ, KK, KK, KK, KK, KK, KK, KK, KK, KK, KK, KK, KK, KK, KK, KK,
    JJ, JJ, KK, KK, KK, KK, KK, KK, KK, KK, KK, KK, KK, KK, KK, KK, KK 
])

RELB = oryx.Assembly(nx=17, ny=17, xpitch=21.42, ypitch=21.42)
RELB.set_assembly([
    JJ, JJ, KK, KK, KK, KK, KK, KK, KK, KK, KK, KK, KK, KK, KK, KK, KK,
    JJ, JJ, KK, KK, KK, KK, KK, KK, KK, KK, KK, KK, KK, KK, KK, KK, KK,
    JJ, JJ, KK, KK, KK, KK, KK, KK, KK, KK, KK, KK, KK, KK, KK, KK, KK,
    JJ, JJ, KK, KK, KK, KK, KK, KK, KK, KK, KK, KK, KK, KK, KK, KK, KK,
    JJ, JJ, KK, KK, KK, KK, KK, KK, KK, KK, KK, KK, KK, KK, KK, KK, KK,
    JJ, JJ, KK, KK, KK, KK, KK, KK, KK, KK, KK, KK, KK, KK, KK, KK, KK,
    JJ, JJ, KK, KK, KK, KK, KK, KK, KK, KK, KK, KK, KK, KK, KK, KK, KK,
    JJ, JJ, KK, KK, KK, KK, KK, KK, KK, KK, KK, KK, KK, KK, KK, KK, KK,
    JJ, JJ, KK, KK, KK, KK, KK, KK, KK, KK, KK, KK, KK, KK, KK, KK, KK,
    JJ, JJ, KK, KK, KK, KK, KK, KK, KK, KK, KK, KK, KK, KK, KK, KK, KK,
    JJ, JJ, KK, KK, KK, KK, KK, KK, KK, KK, KK, KK, KK, KK, KK, KK, KK,
    JJ, JJ, KK, KK, KK, KK, KK, KK, KK, KK, KK, KK, KK, KK, KK, KK, KK,
    JJ, JJ, KK, KK, KK, KK, KK, KK, KK, KK, KK, KK, KK, KK, KK, KK, KK,
    JJ, JJ, KK, KK, KK, KK, KK, KK, KK, KK, KK, KK, KK, KK, KK, KK, KK,
    JJ, JJ, KK, KK, KK, KK, KK, KK, KK, KK, KK, KK, KK, KK, KK, KK, KK,
    JJ, JJ, JJ, JJ, JJ, JJ, JJ, JJ, JJ, JJ, JJ, JJ, JJ, JJ, JJ, JJ, JJ,
    JJ, JJ, JJ, JJ, JJ, JJ, JJ, JJ, JJ, JJ, JJ, JJ, JJ, JJ, JJ, JJ, JJ 
])


P1 = oryx.Planar(nx=5, ny=5)
P1.set_planar([REFB, REFB, REFC, REFF, REFF,
               UOX1, UOX1, RELB, REFC, REFF,
               MOX1, UOX2, UOX1, RELB, REFC,
               UOX2, MOXB, UOX2, UOX1, REFL,
               UOXB, UOX2, MOX1, UOX1, REFL])

core = oryx.Core()
core.set_core([P1], 
              [1], 
              [1])

geom = oryx.Geometry(core)
geom.set_boundary_conditions('west',   'reflective')
geom.set_boundary_conditions('east',   'zero_incoming')
geom.set_boundary_conditions('north',  'zero_incoming')
geom.set_boundary_conditions('south',  'reflective')
geom.set_boundary_conditions('top',    'reflective')
geom.set_boundary_conditions('bottom', 'reflective')
oryx.set_geometry(geom)

oryx.run()


