# Root growth

The simulation of root growth follows the concept proposed by Pedersen et al. (2010). Root dry mass is distributed over depth according to Gerwitz & Page (1974), with rooting depth increasing exponentially with the modified thermal time. The crop-specific maximum rooting depth (`crop_specific_max_rooting_depth`, MONICA 3: `CropSpecificMaxRootingDepth`) is adjusted to the soil's sand content and bulk density of the top layer, if `use_root_depth_adjusted_to_soil` of the crop module parameters is on (the default; MONICA 3: `AdjustRootDepthForSoilProps`):

[R\_{max} = R\_{p\_{max}} \\cdot (1 + R_S) \\cdot (1 + R_D)]

[R_S = -0.6 \\cdot (f_s - 0.5), \\qquad R_D = -0.3 \\cdot \\left(\\frac{\\rho_B}{1000} - 1\\right)]

(R\_{max}) Maximum rooting depth ([m])\
(R\_{p\_{max}}) Crop-specific maximum rooting depth ([m])\
(f_s) Soil sand content (top layer) ([kg , kg^{-1}])\
(\\rho_B) Soil bulk density (top layer) ([kg , m^{-3}])

So a sandy or dense soil lowers, a loamy or loose soil raises the maximum rooting depth. The result is limited to the site's `impenetrable_layer_depth` (MONICA 3: `ImpenetrableLayerDepth`), if given.

The crop-specific root penetration rate into deeper soil layers is reduced at low clay contents. With `use_pasw_root_penetration` (MONICA 3: `__enable_PASW_root_penetration__`, since 3.6.54) it also depends on the plant-available soil water.

*Figure 1: Vertical penetration rate of winter wheat roots in relation to soil clay content.*

The thermal time for root growth is calculated based on a minimum temperature that limits root development:

[DD\_{root} = T\_{av} - T\_{r,min}]

(DD\_{root}) Thermal time for root growth ([^{\\circ}C , d])\
(T\_{av}) Mean daily air temperature ([^{\\circ}C])\
(T\_{r,min}) Minimum temperature for root growth (`minimum_temperature_root_growth`) ([^{\\circ}C])

The daily thermal increment is limited to 20°C.

Accordingly, the rooting depth is calculated as:

[R_z = R\_{ini} + (DD\_{root} - DD\_{lag} ) \\cdot k\_{rz}]

(R_z) Current rooting depth ([m])\
(R\_{ini}) Rooting depth at sowing (`initial_rooting_depth`) ([m])\
(DD\_{root}) Thermal time for root growth ([^{\\circ}C , d])\
(DD\_{lag}) Delay in root initiation (`root_growth_lag`) ([^{\\circ}C , d])\
(k\_{rz}) Root penetration rate (`root_penetration_rate`) ([m , (^{\\circ}C , d)^{-1}])

The root length in the respective soil layer is then calculated from:

[L\_{root} = W\_{root} \\cdot l_r]

(L\_{root}) Total root length ([m , m^{-2}])\
(W\_{root}) Biomass in the root compartment ([kg , m^{-2}])\
(l_r) Crop-specific root length (`specific_root_length`) ([m , kg^{-1}])

The distribution factor for root density in each soil layer is calculated as:

[\\lambda_z = \\begin{cases} \\lambda_0 e^{-a_z\\cdot z} & z < R_z \\ \\lambda_0 e^{-a_z \\cdot z} \\cdot \\left ( 1- \\frac{z-R_z}{q \\cdot R_z - R_z } \\right ) & R_z < z < q \\cdot R_z \\ 0 & z > q \\cdot R_z \\end{cases}]

(\\lambda_z) Distribution factor of root length density at depth (z) ([m , m^{-3}])\
(\\lambda_0) Distribution factor of root length density at depth 0 ([kg , m^{-3}])\
(a_z) Shape factor (`root_form_factor`)\
(z) Depth ([m])\
(R_z) Rooting depth ([m])\
(q) Ratio of absolute to simulated rooting depth

Using factors normalized to the range [0;1], the root length density in each soil layer is calculated as:

\[\\Lambda_z = \\frac{\\lambda_z}{\\sum^{z\_{max}}_{z=1} \\lambda_z} \\cdot L_{root}\]

(\\Lambda_z) Root length density at depth (z) ([m , m^{-3}])\
(\\lambda_z) Distribution factor of root length density at depth (z) ([m , m^{-3}])\
(z\_{max}) Maximum profile depth ([m])\
(L\_{root}) Total root length ([m , m^{-2}])

Finally, the root diameter is assumed to decrease from crops with above-ground storage organs (cereals, maize, rapeseed, etc.) and to remain constant for crops with below-ground storage organs (sugar beet, potato, carrot, etc.):

*Figure 2: Root diameter in relation to soil depth for crops with above-ground (‑‑‑) and below-ground (—) storage organs.*

______________________________________________________________________

#### Reference

- Gerwitz, A., Page, E.R. (1974): An empirical mathematical model to describe plant root systems. J. Apl. Ecol. 11, 773-781.
- Pedersen, A., Zhang, K.F., Thorup-Kristensen, K., Jensen, L.S. (2010): Modelling diverse root density dynamics and deep nitrogen uptake - A simple approach. Plant Soil 326 (1-2), 493-510.
