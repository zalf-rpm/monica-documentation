# Species parameters

Species parameters describe the characteristics that all cultivars of a crop species share. Cultivar-specific properties are set separately ([Cultivar parameters](https://zalf-rpm.github.io/monica-documentation/latest/parameters/crop_parameters/cultivar_parameters/index.md)); together they make a crop (`species`, `cultivar` and `residue` of an entry in the document's `library.crops`, see [Crop parameters](https://zalf-rpm.github.io/monica-documentation/latest/parameters/crop_parameters/overview/index.md)).

The tables list each parameter by its format 2 name, the unit MONICA 4 reads it in, and its MONICA 3 name, which MONICA 4 still reads (with a warning). The examples are the wheat values from `crops/wheat.json` of the `format2` branch of [monica-parameters](https://github.com/zalf-rpm/monica-parameters/tree/format2).

## Conventions

- *number* is any JSON number, *whole number* an integer; *list of ...* is a JSON array.

- A number is in the unit shown. `[value, "unit"]` gives another unit, which MONICA converts if it fits (and rejects if it doesn't). A unit marked *(guess)* is not documented in the code; MONICA accepts only that unit for it and doesn't convert.

- Stage-dependent lists have one entry per developmental stage, in the same order and with the same length as `base_temperature`.

- Organ-dependent lists use this order:

  ```
  1. root
  2. leaf
  3. stem or shoot
  4. storage organ, such as fruit, grain, or ear
  ```

- A parameter that is left out keeps MONICA's default. Lists that an enabled model component needs must nevertheless have the expected number of entries.

______________________________________________________________________

## General and physiological parameters

| Format 2 name                                 | Value        | Unit                              | Description                                                                                                                  | MONICA 3 name                             | Example (format 2)                                 |
| --------------------------------------------- | ------------ | --------------------------------- | ---------------------------------------------------------------------------------------------------------------------------- | ----------------------------------------- | -------------------------------------------------- |
| `name`                                        | text         |                                   | Identifier or name of the crop species                                                                                       | `SpeciesName`, `species_name`             | `"name": "wheat"`                                  |
| `carboxylation_pathway`                       | whole number |                                   | Photosynthetic pathway type: `1` = C3, `2` = C4                                                                              | `CarboxylationPathway`                    | `"carboxylation_pathway": 1`                       |
| `default_radiation_use_efficiency`            | number       | kgCO2 ha-1 h-1 J-1 m2 s *(guess)* | Default radiation-use-efficiency coefficient used by the crop photosynthesis calculation                                     | `DefaultRadiationUseEfficiency`           | `"default_radiation_use_efficiency": 0.5`          |
| `minimum_temperature_for_assimilation`        | number       | °C                                | Lower temperature threshold for photosynthetic assimilation                                                                  | `MinimumTemperatureForAssimilation`       | `"minimum_temperature_for_assimilation": 0`        |
| `optimum_temperature_for_assimilation`        | number       | °C                                | Optimum temperature for photosynthetic assimilation                                                                          | `OptimumTemperatureForAssimilation`       | `"optimum_temperature_for_assimilation": 27`       |
| `maximum_temperature_for_assimilation`        | number       | °C                                | Upper temperature threshold for photosynthetic assimilation                                                                  | `MaximumTemperatureForAssimilation`       | `"maximum_temperature_for_assimilation": 35`       |
| `initial_kc_factor`                           | number       | 1                                 | Crop coefficient at the beginning of crop development                                                                        | `InitialKcFactor`                         | `"initial_kc_factor": 0.4`                         |
| `field_condition_modifier`                    | number       | 1                                 | Multiplier applied to assimilate production to represent unspecified field limitations. A value of `1` applies no reduction. | `FieldConditionModifier`                  | `"field_condition_modifier": 1`                    |
| `assimilate_reallocation`                     | number       | 0-1 *(guess)*                     | Fraction of senescing organ biomass that can be reallocated to the storage organ                                             | `AssimilateReallocation`                  | `"assimilate_reallocation": 0.3`                   |
| `development_acceleration_by_nitrogen_stress` | whole number |                                   | Switch controlling whether nitrogen stress accelerates crop development: normally `0` = disabled and `1` = enabled           | `DevelopmentAccelerationByNitrogenStress` | `"development_acceleration_by_nitrogen_stress": 1` |
| `drought_impact_on_fertility_factor`          | number       | 1 *(guess)*                       | Controls the reduction in reproductive fertility caused by severe drought. A value of `0` disables this response.            | `DroughtImpactOnFertilityFactor`          | `"drought_impact_on_fertility_factor": 0`          |
| `limiting_temperature_heat_stress`            | number       | °C                                | Limiting temperature used by the crop heat-stress response                                                                   | `LimitingTemperatureHeatStress`           | `"limiting_temperature_heat_stress": 40`           |
| `cutting_delay`                               | whole number | d                                 | Number of days for which crop development or growth is delayed after cutting                                                 | `CuttingDelayDays`, `cutting_delay_days`  | `"cutting_delay": 0`                               |

### FvCB photosynthesis and VOC emission parameters

Read by the hourly Farquhar–von Caemmerer–Berry photosynthesis and the VOC emission model. They have built-in defaults (those of wheat) and are rarely set in the parameter files.

| Format 2 name | Value  | Unit         | Description                                                                                                                                                                                                                                                                | MONICA 3 name | Example (format 2) |
| ------------- | ------ | ------------ | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ------------- | ------------------ |
| `vcmax25`     | number | umol m-2 s-1 | Maximum RuBP-saturated rate of carboxylation at 25 °C. Used by the hourly FvCB photosynthesis (`use_hourly_fvcb_photosynthesis`, [crop module parameters](https://zalf-rpm.github.io/monica-documentation/latest/parameters/general_parameters/crop_parameters/index.md)). | `VCMAX25`     |                    |
| `kc25`        | number | umol mol-1   | Michaelis-Menten constant for CO2 at 25 °C (FvCB photosynthesis)                                                                                                                                                                                                           | `KC25`        |                    |
| `ko25`        | number | mmol mol-1   | Michaelis-Menten constant for O2 at 25 °C (FvCB photosynthesis)                                                                                                                                                                                                            | `KO25`        |                    |
| `aekc`        | number | J mol-1      | Activation energy of the Michaelis-Menten constant for CO2 (FvCB photosynthesis)                                                                                                                                                                                           | `AEKC`        |                    |
| `aeko`        | number | J mol-1      | Activation energy of the Michaelis-Menten constant for O2 (FvCB photosynthesis)                                                                                                                                                                                            | `AEKO`        |                    |
| `aevc`        | number | J mol-1      | Activation energy of carboxylation (FvCB photosynthesis)                                                                                                                                                                                                                   | `AEVC`        |                    |
| `ef_iso`      | number | ug gDW-1 h-1 | Isoprene emission factor (VOC emissions)                                                                                                                                                                                                                                   | `EF_ISO`      |                    |
| `ef_mono`     | number | ug gDW-1 h-1 | Emission factor of monoterpenes emitted right after their synthesis (VOC emissions)                                                                                                                                                                                        | `EF_MONO`     |                    |
| `ef_monos`    | number | ug gDW-1 h-1 | Emission factor of monoterpenes that are stored before they are emitted (VOC emissions)                                                                                                                                                                                    | `EF_MONOS`    |                    |

______________________________________________________________________

## Development-stage parameters

| Format 2 name                           | Value           | Unit                 | Description                                                                                                                                                                                      | MONICA 3 name                                                  | Example (format 2)                                                        |
| --------------------------------------- | --------------- | -------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ | -------------------------------------------------------------- | ------------------------------------------------------------------------- |
| `base_temperature`                      | list of numbers | °C                   | Base temperature for thermal-time accumulation in each developmental stage. The array length defines the number of developmental stages.                                                         | `BaseTemperature`                                              | `"base_temperature": [0, 1, 1, 1, 9, 9]`                                  |
| `critical_oxygen_content`               | list of numbers | m3 m-3 *(guess)*     | Critical soil oxygen content for each developmental stage                                                                                                                                        | `CriticalOxygenContent`                                        | `"critical_oxygen_content": [0.08, 0.08, 0.08, 0.08, 0.08, 0.08]`         |
| `stage_max_root_n_concentration`        | list of numbers | kgN kgDM-1 *(guess)* | Maximum root nitrogen concentration in each developmental stage                                                                                                                                  | `StageMaxRootNConcentration`                                   | `"stage_max_root_n_concentration": [0.02, 0.02, 0.012, 0.01, 0.01, 0.01]` |
| `stage_mobilization_from_storage_coeff` | list of numbers | 0-1 *(guess)*        | Stage-specific coefficient controlling mobilization of biomass from the storage organ. If omitted, MONICA initializes one zero for each entry in `critical_oxygen_content`.                      | `StageMobilFromStorageCoeff`, `stage_mobil_from_storage_coeff` |                                                                           |
| `stage_at_max_height`                   | number          |                      | Developmental stage at which the crop reaches its maximum height. Normally specified as a whole stage number.                                                                                    | `StageAtMaxHeight`                                             | `"stage_at_max_height": 3`                                                |
| `stage_at_max_diameter`                 | number          |                      | Stage at which maximum crop diameter is reached. Currently has no effect on subsequent model calculations.                                                                                       | `StageAtMaxDiameter`                                           | `"stage_at_max_diameter": 2`                                              |
| `stage_after_cut`                       | whole number    |                      | Developmental stage to which the crop is reset after cutting. MONICA converts this value to its zero-based internal stage index by subtracting one. Use `0` only for species that are never cut. | `StageAfterCut`                                                | `"stage_after_cut": 0`                                                    |
| `transition_stage_leaf_exp`             | whole number    |                      | Stage through which the early-stage temperature response for leaf expansion is used. `-1` disables the transition.                                                                               | `TransitionStageLeafExp`                                       |                                                                           |

______________________________________________________________________

## Organ parameters

Organ arrays use the order root, leaf, stem/shoot, and storage organ.

| Format 2 name                   | Value              | Unit                        | Description                                                                                                                            | MONICA 3 name                 | Example (format 2)                                           |
| ------------------------------- | ------------------ | --------------------------- | -------------------------------------------------------------------------------------------------------------------------------------- | ----------------------------- | ------------------------------------------------------------ |
| `aboveground_organ`             | list of true/false |                             | Indicates whether each organ contributes to aboveground biomass                                                                        | `AbovegroundOrgan`            | `"aboveground_organ": [false, true, true, true]`             |
| `storage_organ`                 | list of true/false |                             | Indicates which organ is treated as the crop's storage organ                                                                           | `StorageOrgan`                | `"storage_organ": [false, false, false, true]`               |
| `initial_organ_biomass`         | list of numbers    | kgDM ha-1                   | Initial dry-matter biomass of each organ at crop establishment                                                                         | `InitialOrganBiomass`         | `"initial_organ_biomass": [53, 53, 0, 0]`                    |
| `organ_growth_respiration`      | list of numbers    | kgCH2O kgDM-1 *(guess)*     | Organ-specific fraction of allocated assimilates consumed by growth respiration                                                        | `OrganGrowthRespiration`      | `"organ_growth_respiration": [0.306, 0.315, 0.338, 0.291]`   |
| `organ_maintenance_respiration` | list of numbers    | kgCH2O kgDM-1 d-1 *(guess)* | Organ-specific maintenance-respiration coefficient                                                                                     | `OrganMaintenanceRespiration` | `"organ_maintenance_respiration": [0.01, 0.03, 0.015, 0.01]` |
| `max_crop_diameter`             | number             | m                           | Maximum crop diameter. Currently affects only an internal green-area-index variable that is not used by subsequent model calculations. | `MaxCropDiameter`             | `"max_crop_diameter": 0.005`                                 |
| `plant_density`                 | whole number       | plants m-2                  | Number of plants per square meter. Currently has no effect on subsequent model calculations.                                           | `PlantDensity`                | `"plant_density": 220`                                       |

______________________________________________________________________

## Nitrogen parameters

| Format 2 name                         | Value  | Unit                  | Description                                                                                             | MONICA 3 name                           | Example (format 2)                            |
| ------------------------------------- | ------ | --------------------- | ------------------------------------------------------------------------------------------------------- | --------------------------------------- | --------------------------------------------- |
| `minimum_n_concentration`             | number | kgN kgDM-1 *(guess)*  | Minimum nitrogen concentration in aboveground biomass before maximum nitrogen stress is reached         | `MinimumNConcentration`                 | `"minimum_n_concentration": 0.005`            |
| `n_concentration_aboveground_biomass` | number | kgN kgDM-1            | Initial nitrogen concentration in aboveground biomass                                                   | `NConcentrationAbovegroundBiomass`      | `"n_concentration_aboveground_biomass": 0.06` |
| `n_concentration_root`                | number | kgN kgDM-1            | Initial nitrogen concentration in root biomass                                                          | `NConcentrationRoot`                    | `"n_concentration_root": 0.02`                |
| `n_concentration_b0`                  | number | 1 *(guess)*           | Coefficient controlling the biomass-dependent curvature of the critical nitrogen-concentration function | `NConcentrationB0`                      | `"n_concentration_b0": 2`                     |
| `n_concentration_pn`                  | number | 1 *(guess)*           | Scaling parameter of the critical nitrogen-concentration function                                       | `NConcentrationPN`                      | `"n_concentration_pn": 1.6`                   |
| `luxury_n_coeff`                      | number | 1 *(guess)*           | Multiplier defining nitrogen uptake above the critical nitrogen requirement                             | `LuxuryNCoeff`                          | `"luxury_n_coeff": 1.3`                       |
| `part_biological_n_fixation`          | number | 0-1                   | Fraction of crop nitrogen demand that can be supplied by biological nitrogen fixation                   | `PartBiologicalNFixation`               | `"part_biological_n_fixation": 0`             |
| `max_n_uptake_parameter`              | number | kgN m-1 d-1 *(guess)* | Parameter used to limit daily nitrogen uptake as a function of total root length and crop development   | `MaxNUptakeParam`, `max_n_uptake_param` | `"max_n_uptake_parameter": 3.145`             |
| `sampling_depth`                      | number | m                     | Soil depth over which mineral nitrogen is evaluated by the automatic Nmin fertilization method          | `SamplingDepth`                         | `"sampling_depth": 0.9`                       |
| `target_n30`                          | number | kgN ha-1              | Target amount of available mineral nitrogen in the upper 0.30 m of the soil                             | `TargetN30`                             | `"target_n30": 120`                           |
| `target_n_sampling_depth`             | number | kgN ha-1              | Target amount of available mineral nitrogen from the soil surface down to `sampling_depth`              | `TargetNSamplingDepth`                  | `"target_n_sampling_depth": 230`              |

______________________________________________________________________

## Root parameters

| Format 2 name                     | Value  | Unit                 | Description                                                                                                                                      | MONICA 3 name                                      | Example (format 2)                        |
| --------------------------------- | ------ | -------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------ | -------------------------------------------------- | ----------------------------------------- |
| `initial_rooting_depth`           | number | m                    | Rooting depth at crop establishment                                                                                                              | `InitialRootingDepth`                              | `"initial_rooting_depth": 0.1`            |
| `minimum_temperature_root_growth` | number | °C                   | Minimum temperature for active root growth                                                                                                       | `MinimumTemperatureRootGrowth`                     | `"minimum_temperature_root_growth": 0`    |
| `root_growth_lag`                 | number | °C d *(guess)*       | Thermal-time threshold or offset controlling the beginning of rooting-depth growth. Negative values are permitted.                               | `RootGrowthLag`                                    | `"root_growth_lag": -30`                  |
| `root_penetration_rate`           | number | m °C-1 d-1 *(guess)* | Increase in rooting depth per accumulated degree-day                                                                                             | `RootPenetrationRate`                              | `"root_penetration_rate": 0.0011`         |
| `root_distribution_parameter`     | number | 1 *(guess)*          | Legacy root-distribution parameter. Its former calculation is currently commented out. Root distribution is controlled by `root_form_factor`.    | `RootDistributionParam`, `root_distribution_param` | `"root_distribution_parameter": 0.002787` |
| `root_form_factor`                | number | m-1                  | Exponential shape coefficient used to distribute root density over soil depth: the root density falls with `exp(-root_form_factor × depth [m])`. | `RootFormFactor`                                   | `"root_form_factor": 3`                   |
| `specific_root_length`            | number | m g-1 *(guess)*      | Root length per unit root dry-matter biomass. It is used to calculate total root length from root biomass.                                       | `SpecificRootLength`                               | `"specific_root_length": 300`             |

______________________________________________________________________

## Perennial-crop dormancy parameters

| Format 2 name        | Value        | Unit | Description                                                                                | MONICA 3 name      | Example (format 2) |
| -------------------- | ------------ | ---- | ------------------------------------------------------------------------------------------ | ------------------ | ------------------ |
| `dormancy_start_doy` | whole number |      | Day of year on which dormancy begins for a perennial crop. `0` means unset.                | `DormancyStartDoy` |                    |
| `dormancy_end_doy`   | whole number |      | Day of year on which dormancy ends and thermal-time accumulation resumes. `0` means unset. | `DormancyEndDoy`   |                    |

______________________________________________________________________

## Example: `crops/wheat.json`

The wheat species of the `format2` branch of monica-parameters. The values should be calibrated for the intended cultivar, environment, and model configuration; they are not a universally recommended wheat parameterization.

```
{
  "name": "wheat",
  "aboveground_organ": [false, true, true, true],
  "assimilate_reallocation": 0.3,
  "base_temperature": [0, 1, 1, 1, 9, 9],
  "carboxylation_pathway": 1,
  "critical_oxygen_content": [0.08, 0.08, 0.08, 0.08, 0.08, 0.08],
  "cutting_delay": 0,
  "default_radiation_use_efficiency": 0.5,
  "development_acceleration_by_nitrogen_stress": 1,
  "drought_impact_on_fertility_factor": 0,
  "field_condition_modifier": 1,
  "initial_kc_factor": 0.4,
  "initial_organ_biomass": [53, 53, 0, 0],
  "initial_rooting_depth": 0.1,
  "limiting_temperature_heat_stress": 40,
  "luxury_n_coeff": 1.3,
  "max_crop_diameter": 0.005,
  "max_n_uptake_parameter": 3.145,
  "minimum_n_concentration": 0.005,
  "minimum_temperature_for_assimilation": 0,
  "optimum_temperature_for_assimilation": 27,
  "maximum_temperature_for_assimilation": 35,
  "minimum_temperature_root_growth": 0,
  "n_concentration_aboveground_biomass": 0.06,
  "n_concentration_b0": 2,
  "n_concentration_pn": 1.6,
  "n_concentration_root": 0.02,
  "organ_growth_respiration": [0.306, 0.315, 0.338, 0.291],
  "organ_maintenance_respiration": [0.01, 0.03, 0.015, 0.01],
  "part_biological_n_fixation": 0,
  "plant_density": 220,
  "root_distribution_parameter": 0.002787,
  "root_form_factor": 3,
  "root_growth_lag": -30,
  "root_penetration_rate": 0.0011,
  "sampling_depth": 0.9,
  "specific_root_length": 300,
  "stage_after_cut": 0,
  "stage_at_max_diameter": 2,
  "stage_at_max_height": 3,
  "stage_max_root_n_concentration": [0.02, 0.02, 0.012, 0.01, 0.01, 0.01],
  "storage_organ": [false, false, false, true],
  "target_n30": 120,
  "target_n_sampling_depth": 230
}
```

______________________________________________________________________

## Consistency requirements

Before using a species parameter object, verify the following:

- `base_temperature`, `critical_oxygen_content`, `stage_max_root_n_concentration`, and `stage_mobilization_from_storage_coeff` contain one entry for every developmental stage.
- `aboveground_organ`, `storage_organ`, `initial_organ_biomass`, `organ_growth_respiration`, and `organ_maintenance_respiration` contain one entry for every crop organ.
- Exactly one organ is normally marked as the storage organ.
- Stage references are valid for the number of developmental stages.
- `dormancy_start_doy` and `dormancy_end_doy` are set only for perennial crops that use dormancy.
