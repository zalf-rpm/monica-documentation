# Snow

Snow layers are simulated following the idea of Riley and Bonesmo (2005). Below 1.8 °C air temperature (`snow_accumulation_threshold_temperature`, MONICA 3: `SnowAccumulationTresholdTemperature`), an increasing fraction of snow is assumed in the precipitation, which adds to a snow layer; at or below `temperature_limit_for_liquid_water` (−3 °C, MONICA 3: `TemperatureLimitForLiquidWater`) all precipitation is snow. The parameters are those of the [soil moisture parameters](https://zalf-rpm.github.io/monica-documentation/latest/parameters/soil_parameters/soil_moisture_parameters/index.md).

[n_l = \\begin{cases} 1 & T_a \\geq T\_{as} \\ \\frac{T_a - T\_{ls}}{T\_{as} - T\_{ls}} & T\_{ls} < T_a < T\_{as} \\ 0 & T_a \\leq T\_{ls} \\end{cases}]

(n_l) Fraction of liquid precipitation ([mm , mm^{-1}])\
(T_a) Daily mean air temperature ([^{\\circ} C])\
(T\_{ls}) Threshold temperature for liquid water in snow ([^{\\circ} C])\
(T\_{as}) Threshold temperature for snow accumulation ([^{\\circ} C])

The amounts of liquid and snow precipitation are derived from:

[N_l = n_l \\cdot k_l \\cdot N]

(N_l) Liquid precipitation ([mm])\
(n_l) Fraction of liquid precipitation ([mm , mm^{-1}])\
(k_l) Correction factor liquid precipitation (`correction_rain`)\
(N) Precipitation ([mm])

and

[N_s = (1-n_l) \\cdot k_s \\cdot N]

(N_s) Snow precipitation ([mm])\
(n_l) Fraction of liquid precipitation ([mm , mm^{-1}])\
(k_s) Correction factor snow precipitation (`correction_snow`)\
(N) Precipitation ([mm])

The snow layer density is calculated as follows:

[\\rho\_{sn} = \\rho\_{sn,min} + \\Delta\\rho\_{sn, max} \\cdot \\min\\left(1, \\max\\left(0, \\frac{T_a - T\_{ls}}{T\_{as} - T\_{ls}}\\right)\\right)]

(\\rho\_{sn}) Density of fresh snow ([kg , dm^{-3}])\
(\\rho\_{sn , min}) Minimum density of fresh snow (`new_snow_density_min`) ([kg , dm^{-3}])\
(\\Delta\\rho\_{sn , max}) Maximum additional density of fresh snow (`snow_max_additional_density`) ([kg , dm^{-3}])\
(T_a) Daily mean air temperature ([^{\\circ} C])\
(T\_{ls}) Threshold temperature for liquid water in snow ([^{\\circ} C])\
(T\_{as}) Threshold temperature for snow accumulation ([^{\\circ} C])

Snow starts thawing above 0.31 °C (`snow_melt_temperature`):

[W\_{sm} = \\begin{cases} 0 & T_a < T\_{sm} \\ a\_{sm} \\cdot ( T_a - T\_{sm}) & T_a \\geq T\_{sm} \\end{cases}]

(W\_{sm}) Water from melting snow ([mm])\
(a\_{sm}) Snow aging (limited to 4.7)\
(T_a) Daily mean air temperature ([^{\\circ} C])\
(T\_{sm}) Base temperature snow melt ([^{\\circ} C])

where

[a\_{sm} = 1.4 \\cdot \\frac{\\rho_s}{0.1}]

(a\_{sm}) Snow aging (limited to 4.7) ([kg , dm^{-3}])\
(\\rho_s) Snow density ([kg , dm^{-3}])

Liquid water in the snow layer re-freezes below −1.7 °C (`refreeze_temperature`), at most the liquid water in the snow:

[W\_{sf} = p_1 \\cdot (T\_{rf} - \\min(T_a, 0))^{p_2}]

(W\_{sf}) Re-freezing water in the snow layer ([mm])\
(T_a) Daily mean air temperature ([^{\\circ} C])\
(T\_{rf}) Refreeze temperature (`refreeze_temperature`) ([^{\\circ} C])\
(p_1, p_2) Refreeze parameters (`refreeze_parameter1` = 1.5, `refreeze_parameter2` = 0.36)

The water-holding capacity of snow is calculated within given boundaries as:

[C_s = \\frac{0.1 \\cdot C\_{smax}}{\\rho_s}, \\qquad C\_{smin} \\leq C_s \\leq C\_{smax}]

(C_s) Water-holding capacity of snow ([kg , kg^{-1}])\
(C\_{smin}, C\_{smax}) Minimum and maximum water-holding capacity of snow (`snow_retention_capacity_min`, `snow_retention_capacity_max`) ([kg , kg^{-1}])\
(\\rho_s) Snow density ([kg , dm^{-3}])

From this, the amount of water held back in the snow layer can be calculated:

[W\_{sr} = C_s \\cdot W_s]

(W\_{sr}) Liquid water in the snow layer ([mm])\
(C_s) Water-holding capacity of snow ([kg , kg^{-1}])\
(W_s) Water equivalent in the snow layer ([mm])

where

[W_s = W_f + W_l]

(W_s) Water equivalent in the snow layer ([mm])\
(W_f) Water equivalent of the frozen water ([mm])\
(W_l) Liquid water in the snow layer ([mm])

[W_f(t) = W_f(t-\\Delta t) + N_s - W\_{sm} + W\_{sf}]

(W_f(t)) Water equivalent frozen water at time (t) ([mm])\
(W_f(t-\\Delta t)) Water equivalent frozen water at preceding time step ([mm])\
(W\_{sm}) Water from melting snow ([mm])\
(W\_{sf}) Re-freezing water in the snow layer ([mm])

and

[W_l(t) = W_l(t-\\Delta t) + N_l + W\_{sm} - W\_{sf}]

(W_l(t)) Liquid water in the snow layer at time (t) ([mm])\
(W_l(t-\\Delta t)) Liquid water in the snow layer at preceding time step ([mm])\
(W\_{sm}) Water from melting snow ([mm])\
(W\_{sf}) Re-freezing water in the snow layer ([mm])

The amount of liquid water flowing from the snow layer onto the soil surface is calculated for the case (W_l > W\_{sr}) (and no refreezing that day) as

[W_i = W_l - W\_{sr}]

(W_i) Liquid water flowing from the snow layer ([mm])\
(W_l) Liquid water in the snow layer ([mm])\
(W\_{sr}) Liquid water retained in the snow layer ([mm])

Finally, snow height can be calculated as:

[S = \\frac{W_s \\cdot \\rho_W}{\\rho_s}]

(S) Snow height ([mm])\
(W_s) Water equivalent of snow ([mm])\
(\\rho_W) Density of water ([kg , dm^{-3}])\
(\\rho_s) Snow density ([kg , dm^{-3}])
