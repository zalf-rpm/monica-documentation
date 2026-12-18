# Cultivar parameters

Cultivar parameters describe characteristics that may differ between cultivars of the same species. They complement, but do not replace, the [species parameters](https://zalf-rpm.github.io/monica-documentation/latest/parameters/crop_parameters/species_parameters/index.md).

The tables list each parameter by its format 2 name, the unit MONICA 4 reads it in, and its MONICA 3 name, which MONICA 4 still reads (with a warning). The examples are the winter wheat values from `crops/wheat/winter-wheat.json` of the `format2` branch of [monica-parameters](https://github.com/zalf-rpm/monica-parameters/tree/format2).

______________________________________________________________________

## Conventions

- *number* is any JSON number, *whole number* an integer; *list of ...* is a JSON array.

- Stage-dependent lists have one entry per developmental stage of the species.

- Organ-dependent rows have one entry per organ of the species. Organ ids in yield components start at 1:

  ```
  1. root
  2. leaf
  3. stem or shoot
  4. storage organ, such as fruit, grain, or ear
  ```

- A value may be written as a plain number in the unit shown,

  ```
  "max_crop_height": 0.83
  ```

  or with its unit:

  ```
  "max_crop_height": [0.83, "m"]
  ```

  Lists may have a unit as well:

  ```
  "stage_temperature_sum": [[148, 284, 380, 180, 420, 25], "°C d"]
  ```

Units are checked

MONICA 4 checks the unit: one that fits is converted (`[83, "cm"]` for `max_crop_height` becomes 0.83 m), one that doesn't is an error. MONICA 3 read the number and ignored the unit. A unit marked *(guess)* is not documented in the code; MONICA accepts only that unit for it.

______________________________________________________________________

## General and crop-cycle parameters

| Format 2 name       | Value      | Unit | Description                                                                                                                               | MONICA 3 name                   | Example (format 2)           |
| ------------------- | ---------- | ---- | ----------------------------------------------------------------------------------------------------------------------------------------- | ------------------------------- | ---------------------------- |
| `name`              | text       |      | Identifier or name of the cultivar                                                                                                        | `CultivarName`, `cultivar_name` | `"name": "winter wheat"`     |
| `description`       | text       |      | Optional textual description of the cultivar                                                                                              | `Description`                   | `"description": ""`          |
| `is_perennial_crop` | true/false |      | Indicates whether the cultivar is perennial                                                                                               | `Perennial`, `perennial`        | `"is_perennial_crop": false` |
| `is_winter_crop`    | true/false |      | Indicates whether the cultivar is treated as a winter crop. This flag is used by operations that distinguish winter and non-winter crops. | `WinterCrop`, `winter_crop`     | `"is_winter_crop": true`     |

______________________________________________________________________

## Photosynthesis and crop-size parameters

| Format 2 name                     | Value  | Unit           | Description                                                                                                                | MONICA 3 name                 | Example (format 2)                       |
| --------------------------------- | ------ | -------------- | -------------------------------------------------------------------------------------------------------------------------- | ----------------------------- | ---------------------------------------- |
| `max_assimilation_rate`           | number | kgCO2 ha-1 h-1 | Maximum leaf-area-based CO2 assimilation rate                                                                              | `MaxAssimilationRate`         | `"max_assimilation_rate": 30`            |
| `light_extinction_coefficient`    | number | 1              | Beer–Lambert light-extinction coefficient used to calculate the fraction of radiation intercepted by the crop canopy       | `LightExtinctionCoefficient`  |                                          |
| `max_crop_height`                 | number | m              | Maximum potential crop height                                                                                              | `MaxCropHeight`               | `"max_crop_height": [0.83, "m"]`         |
| `crop_height_p1`                  | number | 1 *(guess)*    | Slope parameter of the sigmoid crop-height development function                                                            | `CropHeightP1`                | `"crop_height_p1": 6`                    |
| `crop_height_p2`                  | number | 1 *(guess)*    | Relative-development position parameter of the sigmoid crop-height function                                                | `CropHeightP2`                | `"crop_height_p2": 0.5`                  |
| `crop_specific_max_rooting_depth` | number | m              | Cultivar-specific maximum potential rooting depth. The effective rooting depth may also be constrained by soil properties. | `CropSpecificMaxRootingDepth` | `"crop_specific_max_rooting_depth": 1.3` |

______________________________________________________________________

## Development-stage parameters

The outer index of every stage-dependent array corresponds to a developmental stage.

| Format 2 name               | Value           | Unit    | Description                                                                                                                                                                                                     | MONICA 3 name                                           | Example (format 2)                                                                   |
| --------------------------- | --------------- | ------- | --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ------------------------------------------------------- | ------------------------------------------------------------------------------------ |
| `stage_temperature_sum`     | list of numbers | °C d    | Thermal-time requirement thath must be accumulated in each developmental stage before the crop advances to the next stage                                                                                       | `StageTemperatureSum`                                   | `"stage_temperature_sum": [[148, 284, 380, 180, 420, 25], "°C d"]`                   |
| `optimum_temperature`       | list of numbers | °C      | Stage-specific upper temperature used when calculating effective thermal-time accumulation                                                                                                                      | `OptimumTemperature`                                    | `"optimum_temperature": [[30, 30, 30, 30, 30, 30], "°C"]`                            |
| `base_daylength`            | list of numbers | h       | Stage-specific base or reference day length used with `daylength_requirement` to calculate the photoperiod development factor                                                                                   | `BaseDaylength`                                         | `"base_daylength": [[0, 0, 7, 7, 0, 0], "h"]`                                        |
| `daylength_requirement`     | list of numbers | h       | Stage-specific critical day length. Positive values select the long-day response, negative values select the short-day response, and zero disables photoperiod limitation for that stage.                       | `DaylengthRequirement`                                  | `"daylength_requirement": [[0, 20, 20, 20, 0, 0], "h"]`                              |
| `vernalization_requirement` | list of numbers | d       | Stage-specific effective vernalization-day requirement. A value of zero disables vernalization limitation for that stage.                                                                                       | `VernalisationRequirement`, `vernalisation_requirement` | `"vernalization_requirement": [0, 50, 0, 0, 0, 0]`                                   |
| `drought_stress_threshold`  | list of numbers | 0-1     | Stage-specific threshold for the ratio of actual to potential transpiration. Below this threshold this threshold, drought responses can affect development, photosynthesis, fertility, and biomass calculation. | `DroughtStressThreshold`                                | `"drought_stress_threshold": [1, 0.9, 1, 1, 0.9, 0.8]`                               |
| `specific_leaf_area`        | list of numbers | ha kg-1 | Stage-specific leaf area per unit leaf dry-matter biomass                                                                                                                                                       | `SpecificLeafArea`                                      | `"specific_leaf_area": [[0.002, 0.0018, 0.0017, 0.0016, 0.0015, 0.0015], "ha kg-1"]` |
| `stage_kc_factor`           | list of numbers | 1       | Stage-specific crop coefficient used in crop evapotranspiration and interception calculations                                                                                                                   | `StageKcFactor`                                         | `"stage_kc_factor": [[0.4, 0.7, 1.1, 1.1, 0.8, 0.25], "1"]`                          |

______________________________________________________________________

## Biomass allocation and senescence

The outer array index represents the developmental stage. Each inner array uses the species organ order: root, leaf, stem/shoot, and storage organ.

| Format 2 name                   | Value           | Unit          | Description                                                                                                                                              | MONICA 3 name                 | Example (format 2)                                                                              |
| ------------------------------- | --------------- | ------------- | -------------------------------------------------------------------------------------------------------------------------------------------------------- | ----------------------------- | ----------------------------------------------------------------------------------------------- |
| `assimilate_partitioning_coeff` | list of numbers | 0-1           | Fraction of available assimilates allocated to each organ during each developmental stage. Fractions should normally sum to `1` in active growth stages. | `AssimilatePartitioningCoeff` | `"assimilate_partitioning_coeff": [[0.5, 0.5, 0, 0], [0.2, 0.2, 0.6, 0], [0.13, 0.2, 0.67, ...` |
| `organ_senescence_rate`         | list of numbers | d-1 *(guess)* | Daily senescence rate of each organ during each developmental stage                                                                                      | `OrganSenescenceRate`         | `"organ_senescence_rate": [[0, 0, 0, 0], [0, 0, 0, 0], [0, 0, 0, 0], [0, 0, 0, 0], ...`         |
| `residue_n_ratio`               | number          | 1 *(guess)*   | Ratio of residue nitrogen concentration to primary-yield nitrogen concentration                                                                          | `ResidueNRatio`               | `"residue_n_ratio": 0.5`                                                                        |

______________________________________________________________________

## Heat-stress parameters

| Format 2 name                       | Value  | Unit | Description                                                                   | MONICA 3 name                   | Example (format 2)                                   |
| ----------------------------------- | ------ | ---- | ----------------------------------------------------------------------------- | ------------------------------- | ---------------------------------------------------- |
| `critical_temperature_heat_stress`  | number | °C   | Temperature threshold above which reproductive heat damage begins             | `CriticalTemperatureHeatStress` | `"critical_temperature_heat_stress": [31, "°C"]`     |
| `begin_sensitive_phase_heat_stress` | number | °C d | Cumulative thermal time at which the heat-sensitive reproductive phase begins | `BeginSensitivePhaseHeatStress` | `"begin_sensitive_phase_heat_stress": [620, "°C d"]` |
| `end_sensitive_phase_heat_stress`   | number | °C d | Cumulative thermal time at which the heat-sensitive reproductive phase ends   | `EndSensitivePhaseHeatStress`   | `"end_sensitive_phase_heat_stress": [740, "°C d"]`   |

______________________________________________________________________

## Frost and winter-survival parameters

| Format 2 name              | Value  | Unit        | Description                                                                                                                                                                                               | MONICA 3 name                   | Example (format 2)                  |
| -------------------------- | ------ | ----------- | --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ------------------------------- | ----------------------------------- |
| `lt50`                     | number | °C          | Cultivar-specific temperature at which 50% frost mortality is expected                                                                                                                                    | `LT50cultivar`, `lt50_cultivar` | `"lt50": -24`                       |
| `frost_hardening`          | number | 1 *(guess)* | Coefficient controlling the daily decrease in LT50 caused by cold acclimation                                                                                                                             | `FrostHardening`                | `"frost_hardening": 0.014`          |
| `frost_dehardening`        | number | 1 *(guess)* | Coefficient controlling the daily increase in LT50 caused by deacclimation                                                                                                                                | `FrostDehardening`              | `"frost_dehardening": 5.05`         |
| `respiratory_stress`       | number | 1 *(guess)* | Coefficient controlling the increase in L50 caused by respiratory stress under snow cover.                                                                                                                | `RespiratoryStress`             | `"respiratory_stress": 0.54`        |
| `low_temperature_exposure` | number | 1 *(guess)* | Coefficient intended to control additional LT50 changes caused by extreme low-temperature exposure. The corresponding model calculation is currently disabled, so this parameter currently has no effect. | `LowTemperatureExposure`        | `"low_temperature_exposure": 0.654` |

______________________________________________________________________

## Irrigation parameters

| Format 2 name               | Value  | Unit | Description                                                           | MONICA 3 name            | Example (format 2)                 |
| --------------------------- | ------ | ---- | --------------------------------------------------------------------- | ------------------------ | ---------------------------------- |
| `heat_sum_irrigation_start` | number | °C d | Accumulated crop thermal time at which automatic irrigation may begin | `HeatSumIrrigationStart` | `"heat_sum_irrigation_start": 461` |
| `heat_sum_irrigation_end`   | number | °C d | Accumulated crop thermal time at which automatic irrigation ends      | `HeatSumIrrigationEnd`   | `"heat_sum_irrigation_end": 1676`  |

______________________________________________________________________

## Yield and cutting components

`primary_yield_components`, `secondary_yield_components`, and `cutting_components` contain yield-component objects.

| Format 2 name                | Value                                                                                                                            | Unit | Description                                                                                                                                    | MONICA 3 name                                                | Example (format 2)                                                                           |
| ---------------------------- | -------------------------------------------------------------------------------------------------------------------------------- | ---- | ---------------------------------------------------------------------------------------------------------------------------------------------- | ------------------------------------------------------------ | -------------------------------------------------------------------------------------------- |
| `primary_yield_components`   | list of [yield components](https://zalf-rpm.github.io/monica-documentation/latest/parameters/format2_reference/#yield-component) |      | Organ fractions included in the primary harvested product                                                                                      | `OrganIdsForPrimaryYield`, `organ_ids_for_primary_yield`     | `"primary_yield_components": [{"organ_id": 4, "dry_matter_content": 0.86, "share": 0.85}]`   |
| `secondary_yield_components` | list of [yield components](https://zalf-rpm.github.io/monica-documentation/latest/parameters/format2_reference/#yield-component) |      | Organ fractions included in the secondary harvested product                                                                                    | `OrganIdsForSecondaryYield`, `organ_ids_for_secondary_yield` | `"secondary_yield_components": [{"organ_id": 2, "dry_matter_content": 0.86, "share": 0.8...` |
| `cutting_components`         | list of [yield components](https://zalf-rpm.github.io/monica-documentation/latest/parameters/format2_reference/#yield-component) |      | Organ fractions included in the default cutting or mowing yield. An empty array means that no default cutting yield components are configured. | `OrganIdsForCutting`, `organ_ids_for_cutting`                | `"cutting_components": []`                                                                   |

Each yield component contains:

| Format 2 name        | Value        | Unit        | Description                                                                  | MONICA 3 name                         | Example (format 2) |
| -------------------- | ------------ | ----------- | ---------------------------------------------------------------------------- | ------------------------------------- | ------------------ |
| `organ_id`           | whole number |             | Species organ referenced by the component                                    | `organId`                             |                    |
| `share`              | number       | 0-1         | Fraction of the organ biomass included in the harvested or cut yield         | `yieldPercentage`, `yield_percentage` |                    |
| `dry_matter_content` | number       | kgDM kgFM-1 | Dry-matter fraction used to convert dry-matter yield into fresh-matter yield | `yieldDryMatter`, `yield_dry_matter`  |                    |

`organ_id` must be between `1` and the number of species organs. `share` and `dry_matter_content` are fractions (0–1); `[85, "%"]` gives a percentage.

______________________________________________________________________

## Optional temperature-response parameters

### Leaf-expansion response

These parameters apply only when the temperature-dependent leaf expansion is switched on: `use_temperature_response_of_leaf_expansion` in the [crop module parameters](https://zalf-rpm.github.io/monica-documentation/latest/parameters/general_parameters/crop_parameters/index.md) (`parameters.crop_module`).

| Format 2 name        | Value  | Unit         | Description                                                                   | MONICA 3 name     | Example (format 2) |
| -------------------- | ------ | ------------ | ----------------------------------------------------------------------------- | ----------------- | ------------------ |
| `early_ref_leaf_exp` | number | °C *(guess)* | Reference temperature for the early-stage leaf-expansion temperature response | `EarlyRefLeafExp` |                    |
| `ref_leaf_exp`       | number | °C *(guess)* | Reference temperature for the later-stage leaf-expansion temperature response | `RefLeafExp`      |                    |

The species parameter `transition_stage_leaf_exp` determines when MONICA changes from the early-stage response to the later-stage response.

### Wang-Engel phenology response

These parameters apply only when the Wang-Engel temperature response of the phenology is switched on: `use_wang_engel_temperature_response_in_phenology` in the [crop module parameters](https://zalf-rpm.github.io/monica-documentation/latest/parameters/general_parameters/crop_parameters/index.md).

| Format 2 name                            | Value  | Unit | Description                                      | MONICA 3 name                      | Example (format 2) |
| ---------------------------------------- | ------ | ---- | ------------------------------------------------ | ---------------------------------- | ------------------ |
| `min_development_temperature_wang_engel` | number | °C   | Minimum temperature for phenological development | `MinTempDev_WE`, `min_temp_dev_we` |                    |
| `opt_development_temperature_wang_engel` | number | °C   | Optimum temperature for phenological development | `OptTempDev_WE`, `opt_temp_dev_we` |                    |
| `max_development_temperature_wang_engel` | number | °C   | Maximum temperature for phenological development | `MaxTempDev_WE`, `max_temp_dev_we` |                    |

______________________________________________________________________

## Legacy parameters

| Format 2 name        | Value        | Unit | Description                                                                                                    | MONICA 3 name      | Example (format 2)         |
| -------------------- | ------------ | ---- | -------------------------------------------------------------------------------------------------------------- | ------------------ | -------------------------- |
| `latest_harvest_doy` | whole number |      | Legacy cultivar-level latest-harvest value. It is currently not consumed by the automatic harvest calculation. | `LatestHarvestDoy` | `"latest_harvest_doy": -1` |

______________________________________________________________________

## Example: `crops/wheat/winter-wheat.json`

The winter wheat cultivar of the `format2` branch of monica-parameters. Values that carry a unit there keep it, as documentation.

```
{
  "name": "winter wheat",
  "is_winter_crop": true,
  "assimilate_partitioning_coeff": [[0.5, 0.5, 0, 0], [0.2, 0.2, 0.6, 0], [0.13, 0.2, 0.67, 0], [0, 0, 0.03, 0.97], [0, 0, 0, 1], [0, 0, 0, 0]],
  "base_daylength": [[0, 0, 7, 7, 0, 0], "h"],
  "begin_sensitive_phase_heat_stress": [620, "°C d"],
  "critical_temperature_heat_stress": [31, "°C"],
  "crop_height_p1": 6,
  "crop_height_p2": 0.5,
  "crop_specific_max_rooting_depth": 1.3,
  "daylength_requirement": [[0, 20, 20, 20, 0, 0], "h"],
  "description": "",
  "drought_stress_threshold": [1, 0.9, 1, 1, 0.9, 0.8],
  "end_sensitive_phase_heat_stress": [740, "°C d"],
  "frost_dehardening": 5.05,
  "frost_hardening": 0.014,
  "heat_sum_irrigation_end": 1676,
  "heat_sum_irrigation_start": 461,
  "lt50": -24,
  "latest_harvest_doy": -1,
  "low_temperature_exposure": 0.654,
  "max_assimilation_rate": 30,
  "x-EmpiricalExtinctionCoeffDiffuse": 0.6,
  "max_crop_height": [0.83, "m"],
  "optimum_temperature": [[30, 30, 30, 30, 30, 30], "°C"],
  "cutting_components": [],
  "primary_yield_components": [{"organ_id": 4, "dry_matter_content": 0.86, "share": 0.85}],
  "secondary_yield_components": [{"organ_id": 2, "dry_matter_content": 0.86, "share": 0.85}, {"organ_id": 3, "dry_matter_content": 0.86, "share": 0.9}],
  "organ_senescence_rate": [[0, 0, 0, 0], [0, 0, 0, 0], [0, 0, 0, 0], [0, 0, 0, 0], [0, 0.05, 0, 0], [0, 0.05, 0, 0]],
  "is_perennial_crop": false,
  "residue_n_ratio": 0.5,
  "respiratory_stress": 0.54,
  "specific_leaf_area": [[0.002, 0.0018, 0.0017, 0.0016, 0.0015, 0.0015], "ha kg-1"],
  "stage_kc_factor": [[0.4, 0.7, 1.1, 1.1, 0.8, 0.25], "1"],
  "stage_temperature_sum": [[148, 284, 380, 180, 420, 25], "°C d"],
  "vernalization_requirement": [0, 50, 0, 0, 0, 0]
}
```

Keys MONICA doesn't read

`x-EmpiricalExtinctionCoeffDiffuse` is a key of the MONICA 3 file that no MONICA version reads; the converter kept it as `x-...`. The light extinction coefficient MONICA uses is `light_extinction_coefficient` (default 0.8).
