# Evaporation

Reference evapotranspiration for short-cut grass $ET_0$ is calculated using the Penman-Monteith method (Allen et al., 1998); see [Soil moisture](soil_moisture.md) for the equation. A daily $ET_0$ can also be given with the climate data (element `et0`); MONICA then uses it.

Crop-specific potential evapotranspiration is calculated using crop-specific factors ($k_c$, the cultivar's `stage_kc_factor`, MONICA 3: `StageKcFactor`) during the crop's growth period, and a factor for bare soil between harvest and emergence of the subsequent crop. The $k_c$ factors are coupled to the crop's developmental stages.

$$ET_p = ET_0 \cdot k_c - I$$

$ET_p$ Potential evapotranspiration	$[mm]$<br>
$ET_0$ Reference evapotranspiration	$[mm]$<br>
$k_c$ Crop-specific factor<br>
$I$	Evaporation from interception storage $[mm]$<br>

Without a crop, $k_c$ is `kc_factor_without_crop` of the soil moisture parameters (MONICA 3: `KcFactor`, 0.75); for a sown crop before emergence it is the site's `kc_factor_before_emergence` (MONICA 3: `Bare_soil_KC_factor`, 0.4). $ET_p$ is limited to `max_potential_evapotranspiration` (MONICA 3: `MaxPotentialEvapotranspiration`, 6.5 mm d<sup>-1</sup>, from HERMES).

To what extent evaporation contributes to total evapotranspiration is determined by the ground coverage:

$$E_p = ET_p \cdot (1-\beta)$$

$E_p$ Potential evaporation	$[mm]$<br>
$ET_p$ Potential evapotranspiration	$[mm]$<br>
$\beta$	Ground coverage<br>

Evaporation is limited by water availability and the soil-air vapour pressure gradient. The reduction factor $\varepsilon_1(z)$, which describes the limitation of evaporation by water availability, is determined by an empirical HERMES function (Figure 1), for which the relative water availability is calculated as:

$$W_{ERel}(z) =  \begin{cases} 0 & \theta<0.33 \cdot \theta_{PWP}  \\   \frac{\theta - (0.33 \cdot \theta_{PWP})} {\theta_{FC} - (0.33 \cdot \theta_{PWP})} & \theta \geq 0.33 \cdot \theta_{PWP} \end{cases}$$

$W_{ERel}(z)$ Relative water availability for evaporation in soil layer $z$<br>
$\theta$ Water content in soil layer $z$ $[m^3 \, m^{-3}]$<br>
$\theta_{PWP}$ Water content at permanent wilting point in soil layer $z$ $[m^3 \, m^{-3}]$<br>
$\theta_{FC}$ Water content at field capacity in soil layer $z$ $[m^3 \, m^{-3}]$<br>

![](../../images/model_science/soil_processes/evaporation_fig1.png){ width="50%"}

*Figure 1: The reduction factor for water availability for evaporation $\varepsilon_1(z)$ in relation to the relative water availability for evaporation (Kersebaum, 1989).*

The limitation of evaporation by the soil-air vapour pressure gradient is expressed in two further reduction factors. The first of these &ndash; referred to as the deprivation factor $\varepsilon_2(z)$ &ndash; considers the depth of the soil layer from which the water volume evaporates and thus, although implicitly, the slope of the vapour pressure gradient in the air-filled soil volume. It distributes the potential evaporation over the layers down to the maximum evaporation depth (the shares add up to 1):

$$\varepsilon_2(z) = \frac{a_1 - a_2} {\ln(\zeta + 1) - \frac{\zeta}{\zeta + 1}}$$

$\varepsilon_2(z)$	Reduction factor deprivation depth<br>
$\zeta$	Curvature of the deprivation function (`evaporation_zeta`, MONICA 3: `EvaporationZeta`)<br>

where

$$a_1 = \ln \left( \frac { \frac{Z_{E \,max}}{\Delta z} + \zeta \cdot z}  {\frac{Z_{E \,max}}{\Delta z} + \zeta \cdot (z-1) }\right)$$

and

$$a_2 = \frac{\zeta} {\frac{Z_{E \, max}}{\Delta z} \cdot (\zeta + 1)}$$

$Z_{E \, max}$ Maximum impact depth of evaporation (`maximum_evaporation_impact_depth`, MONICA 3: `MaximumEvaporationImpactDepth`) $[dm]$<br>
$z$	Layer number (from 1 at the surface)<br>
$\Delta z$ Layer thickness $[dm]$<br>

For $|\zeta| < 0.0003$ the factor is $\varepsilon_2(z) = \frac{2}{Z_{E\,max}/\Delta z} - \frac{2z - 1}{(Z_{E\,max}/\Delta z)^2}$.

The second factor expresses in a simple way that almost no water vapour evaporates upwards from a soil layer if the adjacent layer above contains more water, because of a reverse vapour pressure gradient.

$$\varepsilon_3(z)=\begin{cases}0.1 & \theta_z < \theta_{z-1} \\1.0 & \theta_z \geq \theta_{z-1}\end{cases}$$

$\varepsilon_3(z)$ Reduction factor vapour pressure gradient in soil layer $z$<br>
$\theta_z$ Water content in soil layer $z$ $[m^3 \, m^{-3}]$<br>
$\theta_{z-1}$ Water content in soil layer $z-1$ $[m^3 \, m^{-3}]$<br>

The reduction factors for evaporation simply merge to:

$$\varepsilon_z = \varepsilon_1(z) \cdot \varepsilon_2(z) \cdot \varepsilon_3(z)$$

If water is ponding at the soil surface, evaporation is only fed from this pond; the pond evaporates with a $k_c$ of 1.1 (open water). If snow covers the soil, evaporation is set to zero. Sublimation of snow crystals is not explicitly modelled. However, the snow module considers this process in the snow ageing process.

The total actual evaporation adds up from the contribution of the affected layers:

$$E_a = \sum_{z=1}^{z_{E\,max}} E_p \cdot \varepsilon_z$$

$E_a$ Actual evaporation $[mm]$<br>
$E_p$ Potential evaporation	$[mm]$<br>
$\varepsilon_z$	Reduction factor for evaporation in soil layer $z$<br>
$z_{E\,max}$ Lowest soil layer affected by evaporation<br>

!!! info "MONICA 4: the evaporation depth is a depth"
    MONICA 3 lets the layers with an *index* below `MaximumEvaporationImpactDepth` evaporate - five layers for 5 dm, which is 50 cm only with 10 cm layers. MONICA 4 takes the depth: the layers whose top is less than `maximum_evaporation_impact_depth` below the surface. With 10 cm layers both are the same.

---

## FAO-56 dual crop coefficient

With `"evapotranspiration_method": "FAO-56-Dual"` in the simulation parameters (MONICA 3: `evapotranspiration-method`), the potential soil evaporation under an emerged crop follows the FAO-56 dual crop coefficient method (Allen et al., 1998) instead of $(1-\beta) \cdot ET_p$:

$$E_p = ET_0 \cdot K_e, \qquad K_e = K_r \cdot (K_{c\,max} - K_{cb})$$

$K_{cb}$ is the basal crop coefficient (derived from the cultivar's `stage_kc_factor`), $K_{c\,max}$ its upper limit, and $K_r$ the evaporation reduction coefficient from the depletion of the top 10 cm: total and readily evaporable water (TEW, REW), with REW from the KA5 texture class of the top layer or else from its field capacity. The reduction factors $\varepsilon_1$ to $\varepsilon_3$ then distribute $E_p$ over the layers as above. Without an emerged crop the single crop coefficient is used.

!!! note "Fixed in MONICA 4 and 3.7"
    The REW table by KA5 texture class was never used in MONICA 3 up to 3.6.x: the texture classes were compared in mixed case (`"Su2"`) while MONICA writes them in upper case (`"SU2"`), so REW always came from the field capacity. MONICA 4 and the C++ MONICA 3.7 use the table.

### Optional switches (MONICA 4)

MONICA 4 has three switches in the soil moisture parameters for the dual crop coefficient method. They act only with `"FAO-56-Dual"`, and their defaults give the results above:

| Switch | Default | What it does |
|---|---|---|
| `use_dual_kc_without_crop` | `false` | the dual crop coefficient also without an emerged crop (bare soil, sown crop): $K_e = K_r \cdot K_{c\,max}$ with $K_{cb} = 0$ |
| `use_texture_kr` | `false` | $K_r$ from the top layer's texture after Amazirh et al. (2021): $K_r = [0.5 - 0.5 \cos(\pi \, \theta/\theta_{sat})]^P$, with $P$ from $\theta_{1/2} = 0.20 + 0.28 \cdot clay - 0.16 \cdot sand$, instead of TEW/REW; FAO-56's $K_r$ where sand or clay is unknown |
| `use_hermes_reducer_with_dual_kc` | `true` | the HERMES water-availability factor $\varepsilon_1$ also on the dual crop coefficient's evaporation, which $K_r$ already reduces for a dry topsoil; `false`: $K_r$ alone |

These switches are under evaluation; they may change their defaults in a later version.

Two more switches of the soil moisture parameters, also MONICA 4 only and off by default:

- `use_pond_evaporation_by_coverage`: standing water evaporates only with the share of the potential that reaches the ground, $(1 - \beta) \cdot ET_0 \cdot 1.1$, and the crop's transpiration is taken as the crop module computed it.
- `use_infiltration_by_depth`: see [Soil moisture](soil_moisture.md).

___

#### References

* Allen, R.G., Pereira, L.S., Raes, D., Smith, M., 1998. Crop evapotranspiration: Guidelines for computing crop water requirements. FAO Irrigation and Drainage Paper 56, Rome.

* Amazirh, A., Merlin, O., Er-Raki, S., Bouras, E., Chehbouni, A., 2021. Implementing a new texture-based soil evaporation reduction coefficient in the FAO dual crop coefficient method. Agricultural Water Management 250, 106827. [doi:10.1016/j.agwat.2021.106827](https://doi.org/10.1016/j.agwat.2021.106827)

* Kersebaum, K.C., 1989. Die Simulation der Stickstoff-Dynamik von Ackerböden. Dissertation, Universität Hannover.
