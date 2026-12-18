# Soil temperature

The model for soil temperature was taken from the 4C simulation model (Lasch et al., 2002). It uses an empirical function for the description of heat conductivity which was presented by Neusypina (1979):

[\\lambda_h = \\frac{(3.0 \\cdot \\rho_B - 1.7) \\cdot 0.001}{1.0 + (11.5 - 5.0 \\cdot \\rho_B) \\cdot e^{ -50 \\cdot \\left( \\frac{\\theta}{\\rho_B} \\right) ^{1.5} } } \\cdot 418.4]

(\\lambda_h) Soil heat conductivity ([J , m^{-1} , s^{-1} , K^{-1}]) (MONICA uses the daily value, (\\cdot 86400), in (J , m^{-1} , d^{-1} , K^{-1}))\
(\\rho_B) Soil bulk density ([Mg , m^{-3}])\
(\\theta) Soil moisture content ([m^3 , m^{-3}])

A constant soil moisture

The heat conductivity is calculated with a constant soil moisture: the parameter `soil_moisture` of the soil temperature parameters (MONICA 3: `SoilMoisture`, 0.25 m3 m-3), not with the simulated moisture of the day. The factor 0.001 belongs to Neusypina's formula, which gives cal cm-1 s-1 K-1.

Soil heat capacity is calculated according to Abrahamsen & Hansen (2000):

[c_s = \\theta \\cdot \\rho_w \\cdot c_w + \\varepsilon \\cdot \\rho_a \\cdot c_a + o \\cdot \\rho_h \\cdot c_h + (1-\\theta - \\varepsilon - o) \\cdot \\rho_q \\cdot c_q]

(c_s) Volumetric soil heat capacity ([J , m^{-3} , K^{-1}])\
(c_w) Specific heat capacity of water ([J , kg^{-1} , K^{-1}])\
(c_a) Specific heat capacity of air ([J , kg^{-1} , K^{-1}])\
(c_h) Specific heat capacity of soil organic matter ([J , kg^{-1} , K^{-1}])\
(c_q) Specific heat capacity of quartz ([J , kg^{-1} , K^{-1}])\
(\\rho_w) Density of water ([kg , m^{-3}])\
(\\rho_a) Density of air ([kg , m^{-3}])\
(\\rho_h) Density of soil organic matter ([kg , m^{-3}])\
(\\rho_q) Density of soil minerals (quartz) ([kg , m^{-3}])\
(\\theta) Volumetric soil moisture content ([m^{3} , m^{-3}])\
(\\varepsilon) Volumetric soil air content ([m^{3} , m^{-3}])\
(o) Volumetric soil organic matter content ([m^{3} , m^{-3}])

The densities and specific heat capacities are parameters of the [soil temperature parameters](https://zalf-rpm.github.io/monica-documentation/latest/parameters/soil_parameters/soil_temperature_parameters/index.md) (`parameters.soil_temperature`): `water_density`, `air_density`, `humus_density`, `quartz_density` and `specific_heat_capacity_water`, `_air`, `_humus`, `_quartz`.

The soil surface temperature is calculated using minimum and maximum air temperature and global radiation according to Williams et al. (1984):

[T_s(t) = (1-\\alpha) \\cdot \\left(T\_{min}(t) + ( T\_{max}(t) - T\_{min}(t) ) \\cdot \\sqrt{ 0.03 \\cdot R_g(t)} \\right) + \\alpha \\cdot T_s(t-\\Delta t)]

(T_s(t)) Soil surface temperature at time (t) ([^{\\circ}C])\
(T\_{min}) Minimum air temperature in 2 m height ([^{\\circ}C])\
(T\_{max}) Maximum air temperature in 2 m height ([^{\\circ}C])\
(R_g) Global radiation ([MJ , m^{-2} , d^{-1}])\
(\\alpha) Damping (shading) coefficient\
(T_s(t-\\Delta t)) Soil surface temperature at the previous time step ([^{\\circ}C])

The damping coefficient depends on the crop's soil coverage (\\beta):

[\\alpha = 0.1 + \\beta \\cdot d + (1 - \\beta) \\cdot (1 - d)]

with a damping factor (d = 0.8). Global radiation below 8.33 MJ m-2 d-1 is set to 8.33 (low winter radiation). A negative surface temperature is halved (heat released by freezing water), and under a snow cover the surface temperature is the temperature under the snow (see [Soil frost](https://zalf-rpm.github.io/monica-documentation/latest/model_science/soil_processes/soil_frost/index.md)).

MONICA 4: other soil temperature models (experimental)

In MONICA 4 the soil temperature can also be computed by other models in the Crop2ML format, e.g. from the AMEI model intercomparison - instead of MONICA's own code, or alongside it for comparison. This is experimental and not yet ready for production use. See [Modules (Crop2ML)](https://zalf-rpm.github.io/monica-documentation/latest/user_guide/configuration/modules/index.md).

______________________________________________________________________

#### References

- Abrahamsen, P., Hansen, S., 2000. Daisy: an open soil-crop-atmosphere system model. Environmental Modelling & Software 15, 313-330.
- Lasch, P., Lindner, M., Erhard, M., Suckow, F., Wenzel, A., 2002. Regional impact assessment on forest structure and functions under climate change - the Brandenburg case study. Forest Ecology and Management 162, 73-86.
- Neusypina, T.A., 1979. Rascet teplovo rezima pocvi v modeli formirovanija urozaja. Teoreticeskij osnovy i kolicestvennye metody programmirovanija urozaev. Leningrad, 53-62.
- Williams, J.R., Jones, C.A., Dyke, P.T., 1984. A modeling approach to determining the relationship between erosion and soil productivity. Transactions of the ASAE 27, 129-144.
