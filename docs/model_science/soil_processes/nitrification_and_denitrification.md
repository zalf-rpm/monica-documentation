# Nitrification and Denitrification

The turn-over processes of ammonium to nitrate (nitrification) and of nitrate to dinitrogen (denitrification) are described as:

$$N = K_{NO} \cdot c_{NH^+_4} \cdot f_N(T) \cdot f_N(\theta)$$

$N$	Nitrification rate	$[kg \, N \, m^{-3} \, d^{-1}]$<br>
$K_{NO}$ Nitrification rate coefficient at standard conditions $[d^{-1}]$<br>
$c_{NH_4^+}$ $NH_4^+$ concentration in soil	$[kg \, N \, m^{-3}]$<br>
$f_N(T)$ Reduction factor temperature (Fig. 2)<br>
$f_N(\theta)$ Reduction factor soil moisture (Fig. 1)	 

![](../../images/model_science/soil_processes/nitrification_fig1.png)

*Figure 1: $f_N(\theta)$ – Reduction factor for nitrification in dependence of the soil water potential (Abrahamsen and Hansen, 2000).*

![](../../images/model_science/soil_processes/nitrification_fig2.png)

*Figure 2: Reduction factor for nitrification ($f_N(T)$) and denitrification ($f_D(T)$) in dependence of soil temperature (Abrahamsen and Hansen, 2000).*

$$D_{pot} = K_{DO} \cdot \Phi_{CO_2} \cdot f_D(T)$$

$D_{pot}$ Potential denitrification rate $[kg \, N \, m^{-3} \, d^{-1}]$<br>
$K_{DO}$ Specific anaerobic denitrification (`specific_anaerobic_denitrification`, MONICA 3: `SpecAnaerobDenitrification`)<br>
$\Phi_{CO_2}$ CO<sub>2</sub> release rate of the soil microbial biomass $[kg \, C \, m^{-3} \, d^{-1}]$<br>
$f_D(T)$ Reduction factor temperature (Fig. 2, the same function as for nitrification)<br>

![](../../images/model_science/soil_processes/nitrification_fig3.png)

*Figure 3: $f_D(\theta)$ – Reduction factor for denitrification in dependence of water-filled pore space in soil (Abrahamsen and Hansen, 2000).*

$$D_{act} = min \begin{cases} D_{pot} f_D(\theta) \\ V_{NO_3} \cdot C_{NO_3}  \end{cases}$$

$D_{act}$	Actual denitrification rate	$[kg \, N \, m^{-3} \, d^{-1}]$<br>
$D_{pot}$	Potential denitrification rate $[kg \, N \, m^{-3} \, d^{-1}]$<br>
$f_D(\theta)$ Reduction factor soil moisture (Fig. 3)<br>
$V_{NO_3}$ Transport rate coefficient for NO<sub>3</sub><sup>-</sup> (`transport_rate_coeff`, MONICA 3: `TransportRateCoeff`) $[d^{-1}]$<br>
$C_{NO_3}$ Soil NO<sub>3</sub><sup>-</sup> content $[kg \, N \, m^{-3}]$<br>

The parameters are in the [soil organic parameters](../../parameters/soil_parameters/soil_organic_parameters.md).

## STICS nitrification, denitrification and N<sub>2</sub>O

!!! research "Research extension"
    The STICS variants are a **research extension**: not part of MONICA's
    calibrated core model. They are ported from MONICA 3 and give the same
    results as there; whether they give correct results in MONICA has not
    been tested. Use them for studies of these processes, and say so with the
    results.

Alternatively, nitrification, denitrification and the N<sub>2</sub>O emissions can be calculated with the algorithms of the STICS model (since MONICA 3.2.0): the switches `use_nit`, `use_denit` and `use_n2o` and their parameters in the `stics` set of the soil organic parameters.

___

#### References

* Abrahamsen, P., Hansen, S., 2000. Daisy: an open soil-crop-atmosphere system model. Environ. Mod. Software 15, 313-330.