# Crop module parameters

Crop module parameters are settings of MONICA's crop growth model shared by all crops, and its switches for optional process variants. Crop-specific properties are documented separately under [species](https://zalf-rpm.github.io/monica-documentation/latest/parameters/crop_parameters/species_parameters/index.md) and [cultivar](https://zalf-rpm.github.io/monica-documentation/latest/parameters/crop_parameters/cultivar_parameters/index.md) parameters.

They are the set `parameters.crop_module` of a format 2 document (MONICA 3: `CropParameters` in `crop.json`, usually included from `general/crop.json`, and the `__enable_...__` switches of `sim.json`). A document that leaves the set out gets MONICA's defaults, which are the values of `general/crop.json` (see [Parameter reference](https://zalf-rpm.github.io/monica-documentation/latest/parameters/overview/index.md)). The examples are the values of that file on the `format2` branch of [monica-parameters](https://github.com/zalf-rpm/monica-parameters/tree/format2).

______________________________________________________________________

## List of crop parameters

| Format 2 name                        | Value           | Unit                   | Description                                                                                                    | MONICA 3 name                                                                                              | Example (format 2)                           |
| ------------------------------------ | --------------- | ---------------------- | -------------------------------------------------------------------------------------------------------------- | ---------------------------------------------------------------------------------------------------------- | -------------------------------------------- |
| `canopy_reflection_coefficient`      | number          | 0-1                    | Fraction of incoming radiation reflected by the crop canopy                                                    | `CanopyReflectionCoefficient`                                                                              | `"canopy_reflection_coefficient": 0.08`      |
| `growth_respiration_parameter1`      | number          | 1 *(guess)*            | Temperature sensitivity of growth respiration                                                                  | `GrowthRespirationParameter1`                                                                              | `"growth_respiration_parameter1": 0.1`       |
| `growth_respiration_parameter2`      | number          | °C *(guess)*           | Reference temperature for growth respiration                                                                   | `GrowthRespirationParameter2`                                                                              | `"growth_respiration_parameter2": 38`        |
| `maintenance_respiration_parameter1` | number          | 1 *(guess)*            | Temperature sensitivity of maintenance respiration                                                             | `MaintenanceRespirationParameter1`                                                                         | `"maintenance_respiration_parameter1": 0.08` |
| `maintenance_respiration_parameter2` | number          | 1 *(guess)*            | Reference temperature for the maintenance respiration                                                          | `MaintenanceRespirationParameter2`                                                                         | `"maintenance_respiration_parameter2": 44`   |
| `max_crop_n_demand`                  | number          | kgN ha-1 d-1 *(guess)* | Maximum daily crop nitrogen demand                                                                             | `MaxCropNDemand`                                                                                           | `"max_crop_n_demand": 6`                     |
| `minimum_available_n`                | number          | kg m-2                 | Amount of mineral nitrogen left in a soil layer after crop uptake                                              | `MinimumAvailableN`                                                                                        | `"minimum_available_n": 7.5e-05`             |
| `minimum_n_concentration_root`       | number          | kgN kgDM-1             | Minimum nitrogen concentration allowed in root biomass                                                         | `MinimumNConcentrationRoot`                                                                                | `"minimum_n_concentration_root": 0.005`      |
| `reference_albedo`                   | number          | 0-1                    | Reference surface albedo used to calculate evapotranspiration                                                  | `ReferenceAlbedo`                                                                                          | `"reference_albedo": 0.23`                   |
| `reference_leaf_area_index`          | number          | m2 m-2                 | Leaf area index used for the reference canopy calculation                                                      | `ReferenceLeafAreaIndex`                                                                                   | `"reference_leaf_area_index": 1.44`          |
| `reference_max_assimilation_rate`    | number          | kgCO2 ha-1 h-1         | Maximum assimilation rate of the reference canopy                                                              | `ReferenceMaxAssimilationRate`                                                                             | `"reference_max_assimilation_rate": 30`      |
| `saturation_beta`                    | number          | kPa                    | Controls the effect of the vapour pressure deficit on stomatal resistance (it divides the saturation deficit). | `SaturationBeta`                                                                                           | `"saturation_beta": 2.5`                     |
| `stomata_conductance_alpha`          | number          | 1 *(guess)*            | Relates reference photosynthesis to stomatal conductance                                                       | `StomataConductanceAlpha`                                                                                  | `"stomata_conductance_alpha": 40`            |
| `tortuosity`                         | number          | 1 *(guess)*            | Multiplier used when calculating soil nitrogen diffusion towards roots                                         | `Tortuosity`                                                                                               | `"tortuosity": 0.002`                        |
| `use_root_depth_adjusted_to_soil`    | true/false      |                        | Adjusts maximum rooting depth for soil texture and bulk density                                                | `AdjustRootDepthForSoilProps`, `adjust_root_depth_for_soil_props`, `adjust_root_depth_for_soil_properties` |                                              |
| `time_under_anoxia_threshold`        | list of numbers | d                      | Stage-specific time scale used in the oxygen-deficiency response. A single value applies to every stage.       | `TimeUnderAnoxiaThreshold`                                                                                 |                                              |

Legacy parameter

`growth_respiration_reduction` is accepted for compatibility with older parameter files but is not used by the current crop growth calculation.

Units

A number is in the unit shown. `[value, "unit"]` gives another unit, which MONICA 4 converts if it fits (an error if it doesn't); a unit marked *(guess)* is not documented in the code, MONICA accepts only that unit for it.

______________________________________________________________________

## Switches

The process variants of the crop model, all of them in `parameters.crop_module`. MONICA 3 had most of them in `sim.json` as `__enable_..._` keys; MONICA 4 reads those names too.

| Format 2 name                                           | Default | Description                                                                                                                                                          | MONICA 3 name                                                                     |
| ------------------------------------------------------- | ------- | -------------------------------------------------------------------------------------------------------------------------------------------------------------------- | --------------------------------------------------------------------------------- |
| `use_hourly_fvcb_photosynthesis`                        | `false` | The hourly Farquhar–von Caemmerer–Berry photosynthesis (with the species' `vcmax25`, `kc25`, ... parameters) instead of the daily assimilation.                      | `__enable_hourly_FvCB_photosynthesis__`                                           |
| `use_wang_engel_temperature_response_in_photosynthesis` | `false` | The Wang-Engel temperature response of photosynthesis.                                                                                                               | `__enable_Photosynthesis_WangEngelTemperatureResponse__`                          |
| `use_wang_engel_temperature_response_in_phenology`      | `false` | The Wang-Engel temperature response of the development (with the cultivar's Wang-Engel temperatures).                                                                | `__enable_Phenology_WangEngelTemperatureResponse__`                               |
| `use_temperature_response_of_leaf_expansion`            | `false` | The temperature-dependent leaf expansion (with the cultivar's leaf-expansion response parameters).                                                                   | `__enable_T_response_leaf_expansion__`                                            |
| `use_vernalization_factor_fix`                          | `false` | The corrected vernalization factor. A crop may switch it on or off for itself (MONICA 3: `__enable_vernalisation_factor_fix__` in the crop's object of `crop.json`). | `__enable_vernalisation_factor_fix__`                                             |
| `use_pasw_root_penetration`                             | `false` | Root penetration depends on the plant-available soil water.                                                                                                          | `__enable_PASW_root_penetration__`                                                |
| `use_daily_root_biomass_to_soil`                        | `true`  | Dead root biomass goes to the soil organic matter every day.                                                                                                         | `__disable_daily_root_biomass_to_soil__` (inverted: `true` there is `false` here) |
| `use_root_depth_adjusted_to_soil`                       | `true`  | Adjust the rooting depth to the soil properties.                                                                                                                     | `AdjustRootDepthForSoilProps`                                                     |

The crop module set also holds `intercropping`, the parameters of intercropping (see [All names](https://zalf-rpm.github.io/monica-documentation/latest/parameters/format2_reference/#intercropping)).

Note

`latent_heat_of_vaporization` [MJ kg-1] is new in MONICA 4: a value ≤ 0 (the default) keeps MONICA's built-in 0.408 used in the reference evapotranspiration.

______________________________________________________________________

## Example: `general/crop.json`

```
{
  "canopy_reflection_coefficient": 0.08,
  "growth_respiration_parameter1": 0.1,
  "growth_respiration_parameter2": 38,
  "growth_respiration_reduction": 0.7,
  "maintenance_respiration_parameter1": 0.08,
  "maintenance_respiration_parameter2": 44,
  "max_crop_n_demand": 6,
  "minimum_available_n": 7.5e-05,
  "minimum_n_concentration_root": 0.005,
  "reference_albedo": 0.23,
  "reference_leaf_area_index": 1.44,
  "reference_max_assimilation_rate": 30,
  "saturation_beta": 2.5,
  "stomata_conductance_alpha": 40,
  "tortuosity": 0.002
}
```
