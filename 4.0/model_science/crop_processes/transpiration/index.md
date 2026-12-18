# Transpiration

Reference evapotranspiration (ET0) is calculated using the Penman-Monteith method, according to Allen et al. (1998). This method requires the diurnal minimum and maximum temperature, the water vapour pressure deficit, wind velocity, and total global radiation.

[ET_0 = \\frac{0.408 \\cdot \\Delta \\cdot (R_n - G) + \\gamma \\cdot \\frac{900}{T + 273} \\cdot u_2 \\cdot (e_s - e_a) } {\\Delta + \\gamma \\cdot (1+\\frac{r_s}{r_a})}]

(\\Delta) Slope of the vapour pressure curve ([kPa,K^{-1}])\
(R_n) Net radiation at the crop surface ([MJ, m^{-2} , d^{-1}])\
(G) Soil heat flux density ([MJ, m^{-2} , d^{-1}])\
(T) Mean daily air temperature at 2 m height ([^{\\circ} C])\
(u_2) Wind speed at 2 m height ([m , s^{-1}])\
(e_s) Saturation vapour pressure ([kPa])\
(e_a) Actual vapour pressure ([kPa])\
(\\gamma) Psychrometric constant ([kPa , K^{-1}])\
(r_a) Aerodynamic resistance, (208/u_2) ([s, m^{-1}])\
(r_s) Surface resistance ([s, m^{-1}])

where

[\\gamma = 6.65 \\cdot 10^{-4} \\cdot P]

with the atmospheric pressure (P) in kPa (see [Soil moisture](https://zalf-rpm.github.io/monica-documentation/latest/model_science/soil_processes/soil_moisture/index.md)); (G) is 0 for a daily time step.

The surface resistance for the reference evapotranspiration assumes a 12 cm cut grass crop and is calculated using:

[r_s = \\frac {r_1} {1.44}]

(r_1) Stomata resistance; 100 s m–1 ([s , m^{-1}])

For the actual crop, the surface resistance is calculated the same way, from the crop's stomata resistance (below):

[r_s = \\frac{r_1}{1.44}]

(r_s) Surface resistance ([s , m^{-1}])\
(r_1) Stomata resistance of the crop ([s , m^{-1}])

The crop height is calculated using:

[H_c = \\frac{h\_{c,max}}{1+ e^{-a \\cdot (DD\_{relh}-b)}}]

(h\_{c,max}) Crop-specific maximum height (`max_crop_height`) ([m])\
(a, b) Crop-specific parameters (`crop_height_p1`, `crop_height_p2`)\
(DD\_{relh}) Relative crop development for height

where

[DD\_{relh} = \\frac{DD\_{acth}} {DD\_{croph}}]

(DD\_{acth}) Actual temperature sum from emergence ([^{\\circ}C , d])\
(DD\_{croph}) Crop-specific total temperature sum up to maximum height ([^{\\circ}C , d])

Specific leaf weights to calculate (LAI) from the leaf biomass are given for each development stage and adjusted linearly to the relative phenological development.

______________________________________________________________________

The stomata resistance of the actual crop is calculated according to a suggestion of Yu et al. (2001):

[r_1 = \\frac{C_s \\cdot \\left(1+\\frac{e_s - e_a}{\\beta}\\right) } {\\alpha \\cdot A_g}]

(r_1) Stomata resistance ([s , m^{-1}])\
(C_s) CO2 concentration outside the leaf (= (C_a)) ([\\mu mol , mol^{-1}])\
(A_g) Gross CO2 assimilation rate of the reference crop ([mol , m^{-2} , s^{-1}])\
(e_s - e_a) Saturation deficit of the air ([kPa])\
(\\alpha, \\beta) Crop module parameters (`stomata_conductance_alpha`, `saturation_beta`)

In a rough simplification, (C_s) is considered equal to the atmospheric CO2 concentration (C_a). It is taken from the climate data (element `co2`), or the environment parameter `atmospheric_co2` (MONICA 3: `AtmosphericCO2`), or else from a logistic curve of the chosen RCP scenario (`rcp` of the environment parameters, default RCP 8.5) with a seasonal term:

[C_a = c_0 + \\frac{c_1}{1 + e^{-k \\cdot (t\_{dec} - t_0)}} + 2.5 \\cdot \\sin \\left( \\frac{t\_{dec} - 0.5} {0.1592} \\right)]

(C_a) Atmospheric CO2 concentration ([\\mu mol , mol^{-1}])\
(t\_{dec}) Decimal date\
(c_0, c_1, k, t_0) Coefficients of the RCP scenario (e.g. RCP 8.5: 294.27, 2361.06, 0.0287, 2120.53)

______________________________________________________________________

Crop-specific potential evapotranspiration is calculated using also crop-specific factors ((K_c)) during the crop’s growth period, and a factor for bare soil between harvest and emergence of the subsequent crop. The (K_c) factors are coupled to the crop’s developmental stages.

[ET_p = ET_0 \\cdot K_c - I]

(ET_p) Potential evapotranspiration ([mm])\
(ET_0) Reference evapotranspiration ([mm])\
(K_c) Crop-specific factor (`stage_kc_factor`)\
(I) Evaporation from interception storage ([mm])

To what extent transpiration contributes to total evapotranspiration is determined by the ground coverage:

[T_p = ET_p \\cdot \\beta]

(T_p) Potential transpiration ([mm])\
(ET_p) Potential evapotranspiration ([mm])\
(\\beta) Ground coverage

______________________________________________________________________

Transpiration is calculated layer-wise for water uptake from the respective layer, considering root distribution, efficiency, and possible oxygen deficit.

[T_z = T_p \\cdot \\frac {\\omega_z \\cdot \\Lambda_z} {\\sum^{z\_{max}}\_{i=1} \\omega_i \\cdot \\Lambda_j} \\cdot \\zeta_o]

(T_z) Actual transpiration in layer (z) ([mm])\
(T_p) Potential transpiration ([mm])\
(\\omega_z) Root water uptake efficiency in layer (z) (Fig. 1)\
(\\Lambda_z) Root length density in layer (z) ([m , m^{-3}])\
(\\zeta_o) Stress factor oxygen deficit

*Figure 1: Reduction function for transpiration ((\\tau_z)) and for root water uptake efficiency ((\\omega_z)) in dependency of water availability in the respective soil layer.*

Given sufficient amounts of available water, it is removed from the soil layers according to the layer-wise calculated transpiration, from the soil surface downwards. A potential transpiration deficit is calculated for every layer - what the layer can't give:

[\\zeta\_{Wpot} = \\max\\left(0, ; T_z - (\\theta - \\theta\_{PWP}) \\cdot \\Delta z \\cdot 1000 \\right)]

(\\zeta\_{Wpot}) Potential transpiration deficit in layer (z) ([mm])\
(T_z) Planned transpiration from layer (z) ([mm])\
(\\Delta z) Thickness of the soil layer ([m])\
(\\theta) Water content in soil layer ([m^3, m^{-3}])\
(\\theta\_{PWP}) Soil water content at permanent wilting point ([m^3, m^{-3}])

At decreasing water contents water conductivity in the soil is reduced. The resulting reduction of transpiration in the soil layer is calculated as:

[T\_{red} = T_z \\cdot (1-\\tau_z)]

(T\_{red}) Reduced transpiration in layer (z) ([mm])\
(T_z) Actual transpiration in layer (z) ([mm])\
(\\tau_z) Reduction factor water availability (Fig. 1)

The actual transpiration deficit of the respective layer is the larger of both values:

[\\zeta\_{Wact} = \\max(\\zeta\_{Wpot}, T\_{red})]

(\\zeta\_{Wact}) Actual transpiration deficit in layer (z) ([mm])\
(\\zeta\_{Wpot}) Potential transpiration deficit in layer (z) ([mm])\
(T\_{red}) Reduced transpiration in layer (z) ([mm])

The layer's transpiration is reduced by its deficit, and the deficit is passed on to the deeper layers of the root zone, in proportion to their roots (wetter roots below compensate). Only the deficit of the deepest 10 cm of the root zone is lost: this is the water stress.

Changed in MONICA 4 and 3.7

Up to MONICA 3.6.x the deficit was lost only in the deepest *layer* of the root zone, so the water stress depended on the layer thickness. Since MONICA 3.7 and in MONICA 4 it is the deepest 10 cm (with 10 cm layers the same as before). Likewise, there is no water stress when the groundwater is at most 10 cm below the roots (before: one layer).

The total actual transpiration of the crop adds up from the actual transpiration of the layers:

[T_a = \\sum^{z\_{max}}\_{z=1} T_z]

(T_a) Actual transpiration ([mm])\
(T_z) Actual transpiration in layer (z) ([mm])\
(z) Layer number\
(z\_{max}) Lowest layer in soil profile

Crop growth is limited by water availability. Drought stress is indicated by the relation of actual to potential transpiration (Kersebaum, 1995).
