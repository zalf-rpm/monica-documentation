# Transpiration

Reference evapotranspiration $ET0$ is calculated using the Penman-Monteith method, according to Allen et al. (1998). This method requires the diurnal minimum and maximum temperature, the water vapour pressure deficit, wind velocity, and total global radiation.

$$ET_0 = \frac{0.408 \cdot \Delta \cdot (R_n - G) + \gamma \cdot \frac{900}{T + 273} \cdot u_2 \cdot (e_s - e_a) } {\Delta + \gamma \cdot (1+\frac{r_s}{r_a})}$$

$\Delta$ Slope of the vapour pressure curve $[kPa\,K^{-1}]$<br>
$R_n$ Net radiation at the crop surface	$[MJ\, m^{-2} \, d^{-1}]$<br>
$G$	Soil heat flux density $[MJ\, m^{-2} \, d^{-1}]$<br>
$T$	Mean daily air temperature at 2 m height $[^{\circ} C]$<br>
$u_2$ Wind speed at 2 m height $[m \, s^{-1}]$<br>
$e_s$ Saturation vapour pressure $[kPa]$<br>
$e_a$ Actual vapour pressure $[kPa]$<br>
$\gamma$ Psychrometric constant	$[kPa \, K^{-1}]$<br>
$r_a$ Aerodynamic resistance, $208/u_2$ $[s\, m^{-1}]$<br>
$r_s$ Surface resistance $[s\, m^{-1}]$<br>
 
where

$$\gamma = 6.65 \cdot 10^{-4} \cdot P$$

with the atmospheric pressure $P$ in kPa (see [Soil moisture](../soil_processes/soil_moisture.md)); $G$ is 0 for a daily time step.

The surface resistance for the reference evapotranspiration assumes a 12 cm cut grass crop and is calculated using:

$$r_s = \frac {r_1} {1.44}$$

$r_1$ Stomata resistance; 100 s m–1	$[s \, m^{-1}]$

For the actual crop, the surface resistance is calculated the same way, from the crop's stomata resistance (below):

$$r_s = \frac{r_1}{1.44}$$

$r_s$ Surface resistance $[s \, m^{-1}]$<br>
$r_1$ Stomata resistance of the crop $[s \, m^{-1}]$<br>
 
The crop height is calculated using:

$$H_c = \frac{h_{c\,max}}{1+ e^{-a \cdot (DD_{relh}-b)}}$$

$h_{c\,max}$ Crop-specific maximum height (`max_crop_height`) $[m]$<br>
$a, b$ Crop-specific parameters (`crop_height_p1`, `crop_height_p2`)<br>
$DD_{relh}$	Relative crop development for height<br>
 
where

$$DD_{relh} = \frac{DD_{acth}} {DD_{croph}}$$

$DD_{acth}$ Actual temperature sum from emergence $[^{\circ}C \, d]$<br>
$DD_{croph}$ Crop-specific total temperature sum up to maximum height $[^{\circ}C \, d]$<br>
 
Specific leaf weights to calculate $LAI$ from the leaf biomass are given for each development stage and adjusted linearly to the relative phenological development.

---

The stomata resistance of the actual crop is calculated according to a suggestion of Yu et al. (2001):

$$r_1  = \frac{C_s \cdot \left(1+\frac{e_s - e_a}{\beta}\right) } {\alpha \cdot A_g}$$

$r_1$ Stomata resistance $[s \, m^{-1}]$<br>
$C_s$ CO<sub>2</sub> concentration outside the leaf (= $C_a$)	$[\mu mol \, mol^{-1}]$<br>
$A_g$ Gross CO<sub>2</sub> assimilation rate of the reference crop $[mol \, m^{-2} \, s^{-1}]$<br>
$e_s - e_a$ Saturation deficit of the air $[kPa]$<br>
$\alpha, \beta$ Crop module parameters (`stomata_conductance_alpha`, `saturation_beta`)<br>
 
In a rough simplification, $C_s$ is considered equal to the atmospheric CO<sub>2</sub> concentration $C_a$. It is taken from the climate data (element `co2`), or the environment parameter `atmospheric_co2` (MONICA 3: `AtmosphericCO2`), or else from a logistic curve of the chosen RCP scenario (`rcp` of the environment parameters, default RCP 8.5) with a seasonal term:

$$C_a = c_0 + \frac{c_1}{1 + e^{-k \cdot (t_{dec} - t_0)}} + 2.5 \cdot \sin \left( \frac{t_{dec} - 0.5} {0.1592} \right)$$

$C_a$ Atmospheric CO<sub>2</sub> concentration $[\mu mol \, mol^{-1}]$<br>
$t_{dec}$ Decimal date<br>
$c_0, c_1, k, t_0$ Coefficients of the RCP scenario (e.g. RCP 8.5: 294.27, 2361.06, 0.0287, 2120.53)<br>

---

Crop-specific potential evapotranspiration is calculated using also crop-specific factors ($K_c$) during the crop’s growth period, and a factor for bare soil between harvest and emergence of the subsequent crop. The $K_c$ factors are coupled to the crop’s developmental stages.

$$ET_p = ET_0 \cdot K_c - I$$

$ET_p$ Potential evapotranspiration	$[mm]$<br>
$ET_0$ Reference evapotranspiration	$[mm]$<br>
$K_c$ Crop-specific factor (`stage_kc_factor`)<br>
$I$	Evaporation from interception storage $[mm]$<br>
 
To what extent transpiration contributes to total evapotranspiration is determined by the ground coverage:

$$T_p = ET_p \cdot \beta$$

$T_p$ Potential transpiration $[mm]$<br>
$ET_p$ Potential evapotranspiration	$[mm]$<br>
$\beta$	Ground coverage<br>

---

Transpiration is calculated layer-wise for water uptake from the respective layer, considering root distribution, efficiency, and possible oxygen deficit.

$$T_z = T_p \cdot \frac {\omega_z \cdot \Lambda_z}   {\sum^{z_{max}}_{i=1} \omega_i \cdot \Lambda_j} \cdot \zeta_o$$

$T_z$ Actual transpiration in layer $z$	$[mm]$<br>
$T_p$ Potential transpiration $[mm]$<br>
$\omega_z$ Root water uptake efficiency in layer $z$ (Fig. 1)<br>
$\Lambda_z$	Root length density in layer $z$ $[m \, m^{-3}]$<br>
$\zeta_o$ Stress factor oxygen deficit<br>
 
![](../../images/model_science/crop_processes/transpiration_fig1.png){ width="50%" }

*Figure 1: Reduction function for transpiration ($\tau_z$) and for root water uptake efficiency ($\omega_z$) in dependency of water availability in the respective soil layer.*

Given sufficient amounts of available water, it is removed from the soil layers according to the layer-wise calculated transpiration, from the soil surface downwards. A potential transpiration deficit is calculated for every layer - what the layer can't give:

$$\zeta_{Wpot} = \max\left(0, \; T_z - (\theta - \theta_{PWP}) \cdot \Delta z \cdot 1000 \right)$$

$\zeta_{Wpot}$ Potential transpiration deficit in layer $z$	$[mm]$<br>
$T_z$ Planned transpiration from layer $z$	$[mm]$<br>
$\Delta z$ Thickness of the soil layer $[m]$<br>
$\theta$ Water content in soil layer $[m^3\, m^{-3}]$<br>
$\theta_{PWP}$ Soil water content at permanent wilting point $[m^3\, m^{-3}]$<br>
 
At decreasing water contents water conductivity in the soil is reduced. The resulting reduction of transpiration in the soil layer is calculated as:

$$T_{red} = T_z \cdot (1-\tau_z)$$

$T_{red}$ Reduced transpiration in layer $z$ $[mm]$<br>
$T_z$ Actual transpiration in layer $z$ $[mm]$<br>
$\tau_z$ Reduction factor water availability (Fig. 1)<br>
 
The actual transpiration deficit of the respective layer is the larger of both values:

$$\zeta_{Wact} = \max(\zeta_{Wpot}, T_{red})$$

$\zeta_{Wact}$ Actual transpiration deficit in layer $z$ $[mm]$<br>
$\zeta_{Wpot}$ Potential transpiration deficit in layer $z$	$[mm]$<br>
$T_{red}$ Reduced transpiration in layer $z$ $[mm]$<br>

The layer's transpiration is reduced by its deficit, and the deficit is passed on to the deeper layers of the root zone, in proportion to their roots (wetter roots below compensate). Only the deficit of the deepest 10 cm of the root zone is lost: this is the water stress.

!!! info "Changed in MONICA 4 and 3.7"
    Up to MONICA 3.6.x the deficit was lost only in the deepest *layer* of the root zone, so the water stress depended on the layer thickness. Since MONICA 3.7 and in MONICA 4 it is the deepest 10 cm (with 10 cm layers the same as before). Likewise, there is no water stress when the groundwater is at most 10 cm below the roots (before: one layer).

The total actual transpiration of the crop adds up from the actual transpiration of the layers:

$$T_a = \sum^{z_{max}}_{z=1} T_z$$

$T_a$ Actual transpiration $[mm]$<br>
$T_z$ Actual transpiration in layer $z$ $[mm]$<br>
$z$	Layer number<br>
$z_{max}$ Lowest layer in soil profile<br>
 
Crop growth is limited by water availability. Drought stress is indicated by the relation of actual to potential transpiration (Kersebaum, 1995).