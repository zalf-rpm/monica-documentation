# Oxygen deficiency

Oxygen deficiency in the rooted soil volume is determined by the ratio of the actual and the critical air content in the soil, the air content averaged over the root zone, but at least the top 30 cm (the first three layers with 10 cm layers; with other thicknesses the number of layers is rounded). It is assumed that decreasing oxygen concentration in the remaining air volume leads to maximum deficiency effects after a number of days, `TimeUnderAnoxiaThreshold` per developmental stage, a crop module parameter (since 3.6.27).

!!! warning "Off by default since 3.7.3"
    The default of `TimeUnderAnoxiaThreshold` is 365 days for every stage (MONICA 3.7.3 and later), which practically switches the oxygen deficiency off. Set it, e.g. to 4 days (the earlier default), to simulate waterlogging stress.

$$\zeta_O = \max\left(0, \; 1- \frac{t_{anox}} {t_{thr}} \cdot (1 - \zeta_{O_{max}})\right) \qquad t_{anox} \geq t_{thr}$$

$\zeta_O$ Reduction factor oxygen stress <br>
$t_{anox}$ Time under oxygen deficiency $[d]$<br>
$t_{thr}$ Time under anoxia until the effect (`TimeUnderAnoxiaThreshold`) $[d]$<br>
$\zeta_{O_{max}}$ Maximum oxygen deficit <br>

where

$$\zeta_{O_{max}} = \left( \frac{\varepsilon}{\varepsilon_{crit}} \right)    \,\,\,\,\,\,\,\,\,\,\,\,\, \varepsilon < \varepsilon_{crit}$$

$\zeta_{O_{max}}$ Maximum oxygen deficit <br>
$\varepsilon$ Air volume in the soil $[m^3 m^{-3}]$<br>
$\varepsilon_{crit}$ Plant-specific critical soil oxygen content (`CriticalOxygenContent`) $[m^3 m^{-3}]$<br>

Oxygen stress reduces the root water uptake and the assimilation.

---

#### References

* Challinor et al. (2005): Simulation of the impact of high temperature stress on annual crop yields. Agricultural and Forest Meteorology 135, 180 - 189.

* Mirschel, W. & Wenkel, K.-O., 2007. Modelling soil-crop interactions with AGROSIM model family. In: K.C. Kersebaum, J.-M. Hecker, W. Mirschel and M. Wegehenkel (Editors), Modelling water and nutrient dynamics in soil crop systems. Springer, Stuttgart, pp. 59- 74.

* Moriondo et al. (2011): Climate change impact assessment: the role of climate extremes in crop yield simulation. Climatic Change 104 (3-4), 679-701.