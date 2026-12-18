# Soil frost

Soil frost algorithms were taken from Olsen and Haugen (1997), who assumed that the same thermal properties apply across the whole soil profile. The temperatures simulated in the soil temperature module are not considered, because the phase transition between water and ice is not considered. Parameter values were taken from the SOIL model (Jansson, 1991). The frost module requires the soil surface temperature—modified by a possible snow layer—as an input. The ECOMAG model (Motovilov et al., 1999) delivered the approach to describe thawing.

For the heat conductivity calculation of frozen soil, a fixed moisture content at field capacity is assumed. According to Hansson et al. (2004), this moisture content is corrected by:

\[\\theta\_{FCmf} = \\theta\_{FCm} + \\left(1 + 13.05 \\cdot \\theta^{1.06}_{FCm}\\right) \\cdot \\theta_{FCm}\]

The heat conductivity of the frozen soil (\\lambda\_{hf}) is then calculated with (\\theta\_{FCmf}) in Neusypina's function (see [Soil temperature](https://zalf-rpm.github.io/monica-documentation/latest/model_science/soil_processes/soil_temperature/index.md)).

(\\theta\_{FCmf}) Fixed moisture content at field capacity (frozen) ([m^3 , m^{-3}])\
(\\theta\_{FCm}) Fixed moisture content at field capacity ([m^3 , m^{-3}])

The contribution of heat supply from the lower soil to latent heat is determined by:

[q_Q = \\frac{0.3 \\cdot d_F}{Q_I}]

[Q_I = 335 \\cdot \\theta\_{FCm}]

(q_Q) Fraction of heat flux from lower soil to latent heat\
(Q_I) latent heat ([MJ])\
(d_F) Number of frost days ([d])\
(\\theta\_{FCm}) Fixed moisture content at field capacity ([m^3 , m^{-3}])

Frost depth is then derived from:

[z_F = \\sqrt{\\left( \\frac{q_Q}{2} \\right )^2 + 2 \\cdot \\lambda\_{hf} \\cdot \\frac{dd_n}{Q_I}} - \\frac{q_Q}{2}]

(z_F) Frost depth ([m])\
(q_Q) Fraction of heat flux from lower soil to latent heat\
(\\lambda\_{hf}) Heat conductivity of the frozen soil ([MJ , m^{-1} , d^{-1} , K^{-1}])\
(Q_I) latent heat ([MJ])\
(dd_n) Sum of negative degree days since begin of frost ([^{\\circ} C , d])

In the case of soil frost, the daily progression of the thaw front into depth is calculated as:

[\\Delta z_T = \\begin{cases} \\sqrt{\\frac{2 \\cdot \\lambda_h \\cdot | T_s | } {79000 \\cdot \\theta\_{FC}}} & T_s \\geq 0^{\\circ}C \\ - \\sqrt{\\frac{2 \\cdot \\lambda_h \\cdot | T_s | } {79000 \\cdot \\theta\_{FC}}} & T_s < 0^{\\circ}C \\end{cases}]

(\\Delta z_T) Depth increment of the thaw front ([m])\
(\\lambda_h) Heat conductivity of the unfrozen soil ([J , m^{-1} , s^{-1} , K^{-1}])\
(T_s) Temperature beneath the snow layer ([^{\\circ} C])\
(\\theta\_{FC}) Fixed water content at field capacity ([m^3 , m^{-3}])

where

[T_s = \\frac{T_a} {1+\\frac{(10 \\cdot S)}{z_F}}]

(T_s) Temperature beneath the snow layer ([^{\\circ} C])\
(S) Snow height ([m])\
(T_a) Daily mean air temperature ([^{\\circ} C])\
(z_F) Frost depth ([m])

For the case of soil frost, it is assumed that no water moves in the frozen layers ((\\lambda=0)). Water from rainfall or melting snow infiltrates into soil until saturation is reached. The remainder is stored in the surface pond or adds to surface run-off. Once the soil has thawed—i.e. the thaw front has reached the frost front ((z_T > z_F))—gravitational water can pass through the profile, and water from the surface pond can infiltrate. The variables (z_T), (z_F), (dd_n) and (d_F) are then re-set to zero.

______________________________________________________________________

#### References

- Hansson, K., Simunek, J., Mizoguchi, M., Lundin, L.C., van Genuchten, M.T. (2004): Water flow and heat transport in frozen soil: Numerical solution and freeze-thaw applications. Vadose Zone Journal 3, 693-704.
- Jansson, P.E. (1991): The SOIL model - Users manual. 91-6. Swedish University of Agricultural Sciences, Uppsala.
- Motovilov, Y. G., Gottschalk, L., Engeland, K., Belokurov, A. (1999): ECOMAG: Regional model of hydrological cycle - Application to the NOPEX region. 1051. Dept. Geophysics, University of Oslo, Oslo, pp. -88.
- Olsen, P. A., Haugen, L. E. (1997): Jordas termiske egenskaper. 8. Dept. Soil and Water Science, Agricultural University of Norway, Ås, pp. -14.
