# Respiration

Maintenance respiration is calculated for the photo period and for darkness using AGROSIM algorithms (Mirschel and Wenkel, 2007):

[M\_{photo} = \\sum (W_i \\cdot m_i) \\cdot 2^{a\\cdot(T\_{photo} - b)} \\cdot (2-L_N)]

[M\_{dark} = \\sum (W_i \\cdot m_i) \\cdot 2^{a\\cdot(T\_{dark} - b)} \\cdot L_N]

(M\_{photo}) Maintenance respiration during the photo period\
(M\_{dark}) Maintenance respiration in darkness\
(W_i) Dry mass of organ (i) ([kg , m^{-2}])\
(m_i) Specific maintenance respiration of organ (i) (`organ_maintenance_respiration`)\
(T\_{photo}) Mean temperature during the photo period ([^{\\circ} C])\
(T\_{dark}) Mean temperature during the dark period ([^{\\circ} C])\
(a, b) Parameters\
(L_N) Normalized day length ([d])

where

[L_N = 2 - \\left ( \\frac{L_p}{12} \\right )]

(L_N) Normalized day length ([d])\
(L_P) Photoactive day length ([d])

and

[T\_{photo} = T\_{max} - \\left ( \\frac{T\_{max} - T\_{min}} {4} \\right )]

[T\_{dark} = T\_{min} + \\left ( \\frac{T\_{max} - T\_{min}} {4} \\right )]

(T\_{photo}) Mean temperature during the photo period ([^{\\circ} C])\
(T\_{max}) Daily maximum air temperature ([^{\\circ} C])\
(T\_{min}) Daily minimum air temperature ([^{\\circ} C])

Growth respiration is calculated accordingly (`organ_growth_respiration`).

Maintenance respiration is served with priority using assimilates produced by photosynthesis; growth respiration is second in line. Assimilates are assigned to the crop organs according to a partitioning matrix which is organized by the crop’s developmental stages. The crop's development, in turn, is calculated from the sum of degree days and, if applicable, modified for each stage by day length and vernalization requirement.

______________________________________________________________________

#### Reference

- Mirschel, W. and K.-O. Wenkel (2007): Modelling soil-crop interactions with AGROSIM model family. In: K.C. Kersebaum, J.-M. Hecker, W. Mirschel and M. Wegehenkel (Eds.), Modelling water and nutrient dynamics in soil crop systems. Springer, Stuttgart, 59-74.
