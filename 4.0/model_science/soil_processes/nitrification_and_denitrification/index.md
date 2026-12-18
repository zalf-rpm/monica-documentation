# Nitrification and Denitrification

The turn-over processes of ammonium to nitrate (nitrification) and of nitrate to dinitrogen (denitrification) are described as:

[N = K\_{NO} \\cdot c\_{NH^+\_4} \\cdot f_N(T) \\cdot f_N(\\theta)]

(N) Nitrification rate ([kg , N , m^{-3} , d^{-1}])\
(K\_{NO}) Nitrification rate coefficient at standard conditions ([d^{-1}])\
(c\_{NH_4^+}) (NH_4^+) concentration in soil ([kg , N , m^{-3}])\
(f_N(T)) Reduction factor temperature (Fig. 2)\
(f_N(\\theta)) Reduction factor soil moisture (Fig. 1)

*Figure 1: (f_N(\\theta)) – Reduction factor for nitrification in dependence of the soil water potential (Abrahamsen and Hansen, 2000).*

*Figure 2: Reduction factor for nitrification ((f_N(T))) and denitrification ((f_D(T))) in dependence of soil temperature (Abrahamsen and Hansen, 2000).*

[D\_{pot} = K\_{DO} \\cdot \\Phi\_{CO_2} \\cdot f_D(T)]

(D\_{pot}) Potential denitrification rate ([kg , N , m^{-3} , d^{-1}])\
(K\_{DO}) Specific anaerobic denitrification (`specific_anaerobic_denitrification`, MONICA 3: `SpecAnaerobDenitrification`)\
(\\Phi\_{CO_2}) CO2 release rate of the soil microbial biomass ([kg , C , m^{-3} , d^{-1}])\
(f_D(T)) Reduction factor temperature (Fig. 2, the same function as for nitrification)

*Figure 3: (f_D(\\theta)) – Reduction factor for denitrification in dependence of water-filled pore space in soil (Abrahamsen and Hansen, 2000).*

[D\_{act} = min \\begin{cases} D\_{pot} f_D(\\theta) \\ V\_{NO_3} \\cdot C\_{NO_3} \\end{cases}]

(D\_{act}) Actual denitrification rate ([kg , N , m^{-3} , d^{-1}])\
(D\_{pot}) Potential denitrification rate ([kg , N , m^{-3} , d^{-1}])\
(f_D(\\theta)) Reduction factor soil moisture (Fig. 3)\
(V\_{NO_3}) Transport rate coefficient for NO3- (`transport_rate_coeff`, MONICA 3: `TransportRateCoeff`) ([d^{-1}])\
(C\_{NO_3}) Soil NO3- content ([kg , N , m^{-3}])

The parameters are in the [soil organic parameters](https://zalf-rpm.github.io/monica-documentation/latest/parameters/soil_parameters/soil_organic_parameters/index.md).

## STICS nitrification, denitrification and N2O

Research extension

The STICS variants are a **research extension**: not part of MONICA's calibrated core model. They are ported from MONICA 3 and give the same results as there; whether they give correct results in MONICA has not been tested. Use them for studies of these processes, and say so with the results.

Alternatively, nitrification, denitrification and the N2O emissions can be calculated with the algorithms of the STICS model (since MONICA 3.2.0): the switches `use_nit`, `use_denit` and `use_n2o` and their parameters in the `stics` set of the soil organic parameters.

______________________________________________________________________

#### References

- Abrahamsen, P., Hansen, S., 2000. Daisy: an open soil-crop-atmosphere system model. Environ. Mod. Software 15, 313-330.
