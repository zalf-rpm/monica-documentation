# Leaf area and ground coverage

The daily change in the crop’s leaf area index is calculated in MONICA as follows:

[\\frac{d}{dt} LAI = \\frac{d}{dt} W\_{L+} \\cdot \\left( \\Phi\_{L_s} + \\frac{DD\_{acts}}{DD\_{crops}} \\cdot (\\Phi\_{L_e} - \\Phi\_{L_s}) \\cdot dt \\right) -\\frac{d}{dt}W\_{L-} \\cdot \\Phi\_{L_0} \\cdot dt]

(LAI) Leaf area index ([m^2 , m^{-2}])\
(W\_{L+}) Leaf biomass increment ([kg , TM , m^{-2} , d^{-1}])\
(W\_{L-}) Leaf biomass decrement ([kg , TM , m^{-2} , d^{-1}])\
(\\Phi\_{L_s}) Specific leaf area at begin of stage (`specific_leaf_area`) ([m^{2} , kg , TM^{-1}])\
(\\Phi\_{L_e}) Specific leaf area at end of stage ([m^{2} , kg , TM^{-1}])\
(\\Phi\_{L_0}) Initial specific leaf area ([m^{2} , kg , TM^{-1}])\
(DD\_{acts}) Actual temperature sum of developmental stage ([^{\\circ}C , d])\
(DD\_{crops}) Plant-specific temperature sum in developmental stage ([^{\\circ}C , d])\
(t) Time ([d])

Subsequently, the ground coverage is calculated from leaf area index:

[\\beta = 1 - e^{-0.5 \\cdot LAI}]

(\\beta) Degree of ground coverage ([m^{2} , m^{-2}])\
(LAI) Leaf area index
