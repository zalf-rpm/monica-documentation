# Oxygen deficiency

Oxygen deficiency in the rooted soil volume is determined by the ratio of the actual and the critical air content in the soil, the air content averaged over the root zone, but at least the top 30 cm. It is assumed that decreasing oxygen concentration in the remaining air volume leads to maximum deficiency effects after a number of days, `time_under_anoxia_threshold` per developmental stage, a crop module parameter (MONICA 3: `TimeUnderAnoxiaThreshold`, since 3.6.27).

Off by default since 3.7.3

The default of `time_under_anoxia_threshold` is 365 days for every stage (MONICA 3.7.3 and later, MONICA 4), which practically switches the oxygen deficiency off. Set it, e.g. to 4 days (the earlier default), to simulate waterlogging stress.

[\\zeta_O = \\max\\left(0, ; 1- \\frac{t\_{anox}} {t\_{thr}} \\cdot (1 - \\zeta\_{O\_{max}})\\right) \\qquad t\_{anox} \\geq t\_{thr}]

(\\zeta_O) Reduction factor oxygen stress\
(t\_{anox}) Time under oxygen deficiency ([d])\
(t\_{thr}) Time under anoxia until the effect (`time_under_anoxia_threshold`) ([d])\
(\\zeta\_{O\_{max}}) Maximum oxygen deficit

where

[\\zeta\_{O\_{max}} = \\left( \\frac{\\varepsilon}{\\varepsilon\_{crit}} \\right) ,,,,,,,,,,,,, \\varepsilon < \\varepsilon\_{crit}]

(\\zeta\_{O\_{max}}) Maximum oxygen deficit\
(\\varepsilon) Air volume in the soil ([m^3 m^{-3}])\
(\\varepsilon\_{crit}) Plant-specific critical soil oxygen content (`critical_oxygen_content`) ([m^3 m^{-3}])

Oxygen stress reduces the root water uptake and the assimilation.

MONICA 4: 30 cm as a depth

MONICA 3 takes the top 30 cm as a number of layers (3 with 10 cm layers, rounded for others); MONICA 4 takes the layers in the top 30 cm by depth. With 10 cm layers both are the same.

______________________________________________________________________

#### References

- Challinor et al. (2005): Simulation of the impact of high temperature stress on annual crop yields. Agricultural and Forest Meteorology 135, 180 - 189.
- Mirschel, W. & Wenkel, K.-O., 2007. Modelling soil-crop interactions with AGROSIM model family. In: K.C. Kersebaum, J.-M. Hecker, W. Mirschel and M. Wegehenkel (Editors), Modelling water and nutrient dynamics in soil crop systems. Springer, Stuttgart, pp. 59- 74.
- Moriondo et al. (2011): Climate change impact assessment: the role of climate extremes in crop yield simulation. Climatic Change 104 (3-4), 679-701.
