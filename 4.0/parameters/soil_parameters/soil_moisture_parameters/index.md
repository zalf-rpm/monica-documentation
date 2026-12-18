# Soil moisture parameters

These parameters control infiltration, percolation, groundwater discharge, soil evaporation, precipitation partitioning, and snowpack processes.

They are the set `parameters.soil_moisture` of a format 2 document (MONICA 3: `SoilMoistureParameters`, usually included from `general/soil-moisture.json`). A document that leaves the set out gets MONICA's defaults, which are the values of `general/soil-moisture.json` (see [Parameter reference](https://zalf-rpm.github.io/monica-documentation/latest/parameters/overview/index.md)); to change a few, give only those, e.g. `"soil_moisture": {...}`, or include the file with an `override`. The examples are the values of `general/soil-moisture.json` on the `format2` branch of [monica-parameters](https://github.com/zalf-rpm/monica-parameters/tree/format2).

______________________________________________________________________

## List of soil moisture parameters

| Format 2 name                             | Value  | Unit             | Description                                                                                                                                                                                                                              | MONICA 3 name                                                | Example (format 2)                               |
| ----------------------------------------- | ------ | ---------------- | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ------------------------------------------------------------ | ------------------------------------------------ |
| `correction_rain`                         | number | 1                | Multiplier applied to the liquid fraction of net precipitation after rain–snow partitioning                                                                                                                                              | `CorrectionRain`                                             | `"correction_rain": 1`                           |
| `correction_snow`                         | number | 1                | Multiplier applied to the solid fraction of net precipitation after rain–snow partitioning                                                                                                                                               | `CorrectionSnow`                                             | `"correction_snow": 1.14`                        |
| -                                         |        | m                | **Not read by MONICA.** Legacy parameter retained in the standard parameter file. It is not read or used by the current MONICA core.                                                                                                     | `CriticalMoistureDepth`                                      | `"x-CriticalMoistureDepth": 0.3`                 |
| `evaporation_zeta`                        | number | 1 *(guess)*      | Shape factor used to distribute potential soil evaporation over the evaporation-affected soil layers. The implementation expects a value approximately in the range 0–40.                                                                | `EvaporationZeta`                                            | `"evaporation_zeta": 40`                         |
| `groundwater_discharge`                   | number | mm d-1           | Prescribed water flux used for drainage in soil layers influenced by groundwater (the percolation rate at the groundwater table).                                                                                                        | `GroundwaterDischarge`                                       | `"groundwater_discharge": 3`                     |
| `hydraulic_conductivity_reduction`        | number | 0-1              | Multiplier applied to saturated hydraulic conductivity when calculating infiltration. The frost module may modify the effective multiplier according to soil frost and thaw conditions.                                                  | `HydraulicConductivityRedux`, `hydraulic_conductivity_redux` | `"hydraulic_conductivity_reduction": 0.1`        |
| `kc_factor_without_crop`                  | number | 1                | Fallback crop coefficient used to calculate potential evapotranspiration as `ET₀ × Kc` when no crop is growing. When a crop is present, the crop module supplies its own Kc value.                                                       | `KcFactor`, `kc_factor`                                      | `"kc_factor_without_crop": 0.75`                 |
| `max_percolation_rate`                    | number | mm d-1           | Maximum downward percolation rate allowed for a soil layer during one daily timestep                                                                                                                                                     | `MaxPercolationRate`                                         | `"max_percolation_rate": 10`                     |
| `maximum_evaporation_impact_depth`        | number | dm               | Maximum depth over which potential soil evaporation is distributed (compared with the layers' top depth).                                                                                                                                | `MaximumEvaporationImpactDepth`                              | `"maximum_evaporation_impact_depth": 5`          |
| `moisture_init_value`                     | number | 0-1 *(guess)*    | Legacy/reserved initial-moisture parameter. It is read and serialized but is not currently used to initialize soil moisture in the MONICA core.                                                                                          | `MoistureInitValue`                                          | `"moisture_init_value": 0`                       |
| `new_snow_density_min`                    | number | kg L-1 *(guess)* | Minimum density of newly fallen snow                                                                                                                                                                                                     | `NewSnowDensityMin`                                          | `"new_snow_density_min": 0.1`                    |
| `refreeze_parameter1`                     | number | 1 *(guess)*      | Coefficient controlling the amount of liquid water that refreezes in the snowpack below `refreeze_temperature`                                                                                                                           | `RefreezeParameter1`                                         | `"refreeze_parameter1": 1.5`                     |
| `refreeze_parameter2`                     | number | 1 *(guess)*      | Exponent applied to the temperature difference in the snow-refreezing equation                                                                                                                                                           | `RefreezeParameter2`                                         | `"refreeze_parameter2": 0.36`                    |
| `refreeze_temperature`                    | number | °C               | Temperature threshold below which liquid water in the snowpack may refreeze                                                                                                                                                              | `RefreezeTemperature`                                        | `"refreeze_temperature": -1.7`                   |
| `saturated_hydraulic_conductivity`        | number | mm d-1 *(guess)* | Saturated hydraulic conductivity used by the infiltration calculation. The configured value is applied uniformly to the soil-moisture layers.                                                                                            | `SaturatedHydraulicConductivity`                             | `"saturated_hydraulic_conductivity": 8640`       |
| `snow_accumulation_threshold_temperature` | number | °C               | Upper temperature threshold for precipitation partitioning. At or above this temperature, precipitation is entirely liquid. Between this value and `temperature_limit_for_liquid_water`, precipitation is divided between rain and snow. | `SnowAccumulationTresholdTemperature`                        | `"snow_accumulation_threshold_temperature": 1.8` |
| `snow_max_additional_density`             | number | kg L-1 *(guess)* | Maximum density increment above `new_snow_density_min`. Together, the two parameters define the maximum modeled snow density.                                                                                                            | `SnowMaxAdditionalDensity`                                   | `"snow_max_additional_density": 0.25`            |
| `snow_melt_temperature`                   | number | °C               | Base temperature above which snowmelt can occur                                                                                                                                                                                          | `SnowMeltTemperature`                                        | `"snow_melt_temperature": 0.31`                  |
| `snow_packing`                            | number | 1 *(guess)*      | Fractional increase used when calculating daily compaction of the existing snowpack                                                                                                                                                      | `SnowPacking`                                                | `"snow_packing": 0.01`                           |
| `snow_retention_capacity_max`             | number | 0-1 *(guess)*    | Maximum fraction of snow water equivalent that the snowpack can retain as liquid water. Liquid water above the retention capacity is released from the snowpack.                                                                         | `SnowRetentionCapacityMax`                                   | `"snow_retention_capacity_max": 0.17`            |
| `snow_retention_capacity_min`             | number | 0-1 *(guess)*    | Minimum fraction of snow water equivalent that the snowpack can retain as liquid water                                                                                                                                                   | `SnowRetentionCapacityMin`                                   | `"snow_retention_capacity_min": 0.05`            |
| `surface_roughness`                       | number | m *(guess)*      | Average amplitude of surface micro-elevations. It affects temporary surface-water storage and surface-runoff calculations.                                                                                                               | `SurfaceRoughness`                                           | `"surface_roughness": 0.02`                      |
| `temperature_limit_for_liquid_water`      | number | °C               | Lower temperature threshold for precipitation partitioning. At or below this temperature, incoming precipitation is entirely snow.                                                                                                       | `TemperatureLimitForLiquidWater`                             | `"temperature_limit_for_liquid_water": -3`       |
| `xsa_critical_soil_moisture`              | number | 1 *(guess)*      | Calibration factor used by the THESEUS soil-evaporation reduction method when calculating critical soil moisture under crop cover                                                                                                        | `XSACriticalSoilMoisture`                                    | `"xsa_critical_soil_moisture": 0.1`              |

Note

All parameters apply globally to the soil profile unless otherwise specified.

Units

A number is in the unit shown. `[value, "unit"]` gives another unit, which MONICA 4 converts if it fits (an error if it doesn't); a unit marked *(guess)* is not documented in the code, MONICA accepts only that unit for it. MONICA 3 ignored the unit string.

______________________________________________________________________

## New in MONICA 4

These parameters and switches don't exist in MONICA 3. Their defaults give MONICA 3's results.

| Format 2 name                      | Value      | Unit   | Description                                                                                                                                                                                                                                                                                                                                                                                    | Default |
| ---------------------------------- | ---------- | ------ | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ------- |
| `max_potential_evapotranspiration` | number     | mm d-1 | Cap of the potential evapotranspiration (HERMES), formerly a fixed value in the code.                                                                                                                                                                                                                                                                                                          | `6.5`   |
| `use_infiltration_by_depth`        | true/false |        | Limits the daily infiltration by the free pore space down to `infiltration_depth` (instead of the top layer's), with the moisture deficit averaged over that depth, and fills those layers from the top. The infiltration then no longer depends on the layer thickness.                                                                                                                       | `false` |
| `infiltration_depth`               | number     | m      | The depth used by `use_infiltration_by_depth`.                                                                                                                                                                                                                                                                                                                                                 | `0.1`   |
| `use_pond_evaporation_by_coverage` | true/false |        | With standing water on the surface, the water evaporates in place of the soil, not of the crop: only the share of the potential evaporation that reaches the ground, (1 − soil coverage) × ET0 × 1.1 (capped); the crop's transpiration is taken from the layers as the crop module computed it. Only with MONICA's own evapotranspiration (no evapotranspiration module).                     | `false` |
| `use_dual_kc_without_crop`         | true/false |        | FAO-56 dual Kc only (`evapotranspiration_method: "FAO-56-Dual"`, [simulation parameters](https://zalf-rpm.github.io/monica-documentation/latest/parameters/general_parameters/simulation_parameters/index.md)): the soil evaporation also on days without an emerged crop (bare soil, sown) from the dual Kc, Ke = Kr × Kcmax with Kcb = 0, instead of the bare-soil Kc × the HERMES reducers. | `false` |
| `use_texture_kr`                   | true/false |        | FAO-56 dual Kc only: the evaporation reduction coefficient Kr from the top layer's texture (Amazirh et al. 2021, [doi:10.1016/j.agwat.2021.106827](https://doi.org/10.1016/j.agwat.2021.106827)), Kr = [0.5 − 0.5 cos(π θ/θsat)]P with P from θ½ = 0.20 + 0.28 clay − 0.16 sand, instead of FAO-56's TEW/REW. Where sand or clay is unknown, FAO's Kr is used.                                 | `false` |
| `use_hermes_reducer_with_dual_kc`  | true/false |        | FAO-56 dual Kc only: the HERMES moisture reducer also on the dual Kc's soil evaporation, which Kr already reduces for a dry topsoil. `false`: Kr alone reduces for dryness.                                                                                                                                                                                                                    | `true`  |

All of them are read under their format 2 names; the older spellings `MaxPotentialEvapotranspiration`, `InfiltrationByDepth`, `InfiltrationDepth`, `PondEvaporationByCoverage`, `dual_kc_without_crop`, `texture_kr` and `hermes_reducer_with_dual_kc` are accepted too.

______________________________________________________________________

## Rain and snow partitioning

MONICA divides net precipitation into liquid and solid fractions using two temperature thresholds:

1. At or above `snow_accumulation_threshold_temperature`, all precipitation is treated as rain.
1. At or below `temperature_limit_for_liquid_water`, all precipitation is treated as snow.
1. Between the two thresholds, precipitation is divided linearly between rain and snow.

The resulting liquid and solid fractions are multiplied by `correction_rain` and `correction_snow`, respectively.

______________________________________________________________________

## Example: `general/soil-moisture.json`

```
{
  "correction_rain": 1,
  "correction_snow": 1.14,
  "x-CriticalMoistureDepth": 0.3,
  "evaporation_zeta": 40,
  "groundwater_discharge": 3,
  "hydraulic_conductivity_reduction": 0.1,
  "kc_factor_without_crop": 0.75,
  "max_percolation_rate": 10,
  "maximum_evaporation_impact_depth": 5,
  "moisture_init_value": 0,
  "new_snow_density_min": 0.1,
  "refreeze_parameter1": 1.5,
  "refreeze_parameter2": 0.36,
  "refreeze_temperature": -1.7,
  "saturated_hydraulic_conductivity": 8640,
  "snow_accumulation_threshold_temperature": 1.8,
  "snow_max_additional_density": 0.25,
  "snow_melt_temperature": 0.31,
  "snow_packing": 0.01,
  "snow_retention_capacity_max": 0.17,
  "snow_retention_capacity_min": 0.05,
  "surface_roughness": 0.02,
  "temperature_limit_for_liquid_water": -3,
  "xsa_critical_soil_moisture": 0.1
}
```
