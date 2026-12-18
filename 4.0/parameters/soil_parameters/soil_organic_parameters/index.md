# Soil organic parameters

The soil organic parameters are the set `parameters.soil_organic` of a format 2 document (MONICA 3: `SoilOrganicParameters` in `site.json`, usually included from `general/soil-organic.json`).

The parameters control:

- soil organic matter (SOM) turnover
- soil microbial biomass (SMB) turnover
- added organic matter (AOM) decomposition
- nitrogen mineralization and immobilization
- urea hydrolysis and ammonia volatilization
- nitrification, denitrification, and N2O production
- optional STICS-based nitrogen transformations

A document that leaves the set out gets MONICA's defaults, which are the values of `general/soil-organic.json` (see [Parameter reference](https://zalf-rpm.github.io/monica-documentation/latest/parameters/overview/index.md)). The examples are the values of that file on the `format2` branch of [monica-parameters](https://github.com/zalf-rpm/monica-parameters/tree/format2).

______________________________________________________________________

## Conventions

- A number is in the unit shown. It may also be written with its unit, which MONICA 4 checks and converts if it fits:

  ```
  "temperature_decomposition_optimal": [38.2, "°C"]
  ```

  A unit marked *(guess)* is not documented in the code; MONICA accepts only that unit for it.

  - Only the parameters that differ from the defaults need to be given, e.g. `"soil_organic": {"q10_factor": 2.9}`.

______________________________________________________________________

## List of soil organic parameters

| Format 2 name                           | Value  | Unit              | Description                                                                                                                                                                                                       | MONICA 3 name                                                 | Example (format 2)                                          |
| --------------------------------------- | ------ | ----------------- | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ------------------------------------------------------------- | ----------------------------------------------------------- |
| `q10_factor`                            | number | 1                 | Empirical sensitivity and shape parameter in MONICA's soil temperature response for decomposition                                                                                                                 | `QTenFactor`, `q_ten_factor`                                  | `"q10_factor": 3.15`                                        |
| `temperature_decomposition_optimal`     | number | °C                | Temperature parameter defining the optimum region of the empirical decomposition temperature response                                                                                                             | `TempDecOptimal`, `temp_dec_optimal`                          | `"temperature_decomposition_optimal": [38.2, "°C"]`         |
| `moisture_decomposition_optimal`        | number | 0-1               | Water-filled pore space (WFPS) fraction at which the decomposition moisture response is maximal. A value of `0.45` means 45% of saturation.                                                                       | `MoistureDecOptimal`, `moisture_dec_optimal`                  | `"moisture_decomposition_optimal": [0.45, "0-1"]`           |
| `aom_fast_max_c_to_n`                   | number | 1                 | Maximum C:N ratio assigned to the fast AOM pool                                                                                                                                                                   | `AOM_FastMaxC_to_N`                                           | `"aom_fast_max_c_to_n": 1000`                               |
| `aom_fast_utilization_efficiency`       | number | 0-1               | Fraction of decomposed fast AOM carbon incorporated into fast microbial biomass                                                                                                                                   | `AOM_FastUtilizationEfficiency`                               | `"aom_fast_utilization_efficiency": 0.27`                   |
| `aom_slow_utilization_efficiency`       | number | 0-1               | Fraction of decomposed slow AOM carbon incorporated into microbial biomass                                                                                                                                        | `AOM_SlowUtilizationEfficiency`                               | `"aom_slow_utilization_efficiency": 0.16`                   |
| `activation_energy`                     | number | J mol-1           | Activation energy used in the Arrhenius temperature response for urea hydrolysis                                                                                                                                  | `ActivationEnergy`                                            | `"activation_energy": 41000`                                |
| `ammonia_oxidation_rate_coeff_standard` | number | d-1               | Standard rate coefficient for oxidation of ammonium to nitrite in the standard nitrification model                                                                                                                | `AmmoniaOxidationRateCoeffStandard`                           | `"ammonia_oxidation_rate_coeff_standard": [0.1, "d-1"]`     |
| `atmospheric_resistance`                | number | s m-1             | Compatibility parameter historically associated with NH3 volatilization. It is loaded and serialized but is not used by the current soil organic calculations.                                                    | `AtmosphericResistance`                                       | `"atmospheric_resistance": [0.0025, "s m-1"]`               |
| `cn_ratio_smb`                          | number | 1                 | C:N ratio of the soil microbial biomass                                                                                                                                                                           | `CN_Ratio_SMB`                                                | `"cn_ratio_smb": 6.7`                                       |
| `denit1`                                | number | 1 *(guess)*       | Moisture-response value at the upper intermediate breakpoint of the standard denitrification response. With the default settings, the response reaches `0.2` at a WFPS of 0.9.                                    | `Denit1`                                                      | `"denit1": 0.2`                                             |
| `denit2`                                | number | 1 *(guess)*       | Nominal lower WFPS breakpoint used by the standard denitrification moisture-response interpolation                                                                                                                | `Denit2`                                                      | `"denit2": 0.8`                                             |
| `denit3`                                | number | 1 *(guess)*       | Nominal upper intermediate WFPS breakpoint used by the standard denitrification moisture-response interpolation                                                                                                   | `Denit3`                                                      | `"denit3": 0.9`                                             |
| `hydrolysis_km`                         | number | mol L-1 *(guess)* | Michaelis-Menten half-saturation constant for urea hydrolysis                                                                                                                                                     | `HydrolysisKM`                                                | `"hydrolysis_km": 0.00334`                                  |
| `hydrolysis_p1`                         | number | 1 *(guess)*       | First empirical coefficient used to derive the maximum urea hydrolysis rate from soil organic matter                                                                                                              | `HydrolysisP1`                                                | `"hydrolysis_p1": 4.259e-12`                                |
| `hydrolysis_p2`                         | number | 1 *(guess)*       | Second empirical coefficient used to derive the maximum urea hydrolysis rate from soil organic matter                                                                                                             | `HydrolysisP2`                                                | `"hydrolysis_p2": 1.408e-12`                                |
| `immobilization_rate_coeff_nh4`         | number | d-1               | Maximum fraction of soil ammonium available for microbial immobilization per day                                                                                                                                  | `ImmobilisationRateCoeffNH4`, `immobilisation_rate_coeff_nh4` | `"immobilization_rate_coeff_nh4": [0.5, "d-1"]`             |
| `immobilization_rate_coeff_no3`         | number | d-1               | Maximum fraction of soil nitrate available for microbial immobilization per day                                                                                                                                   | `ImmobilisationRateCoeffNO3`, `immobilisation_rate_coeff_no3` | `"immobilization_rate_coeff_no3": [0.5, "d-1"]`             |
| `inhibitor_nh3`                         | number | kgN m-3           | Half-saturation-style coefficient in the NH3 inhibition factor applied to nitrite oxidation                                                                                                                       | `Inhibitor_NH3`                                               | `"inhibitor_nh3": [1, "kg N m-3"]`                          |
| `limit_clay_effect`                     | number | kg kg-1           | Parameter controlling the clay modifier applied to microbial maintenance. With the default decomposition response, it acts as the lower/asymptotic value of the clay response.                                    | `LimitClayEffect`                                             | `"limit_clay_effect": [0.25, "kg kg-1"]`                    |
| `max_mineralization_depth`              | number | m                 | Target maximum soil depth included in organic matter turnover and mineralization. Whole model layers are included until their cumulative depth reaches or exceeds this value.                                     | `MaxMineralisationDepth`, `max_mineralisation_depth`          | `"max_mineralization_depth": 0.4`                           |
| `n2o_production_rate`                   | number | d-1               | Rate coefficient applied to the nitrite pool in the standard N2O production calculation, together with temperature and pH response factors.                                                                       | `N2OProductionRate`                                           | `"n2o_production_rate": [0.015, "d-1"]`                     |
| `nitrite_oxidation_rate_coeff_standard` | number | d-1               | Standard rate coefficient for oxidation of nitrite to nitrate in the standard nitrification model                                                                                                                 | `NitriteOxidationRateCoeffStandard`                           | `"nitrite_oxidation_rate_coeff_standard": [0.2, "d-1"]`     |
| `part_smb_fast_to_som_fast`             | number | kg kg-1           | Fraction of dead fast microbial biomass transferred to the fast SOM pool                                                                                                                                          | `PartSMB_Fast_to_SOM_Fast`                                    | `"part_smb_fast_to_som_fast": 0.66`                         |
| `part_smb_slow_to_som_fast`             | number | kg kg-1           | Fraction of dead slow microbial biomass transferred to the fast SOM pool                                                                                                                                          | `PartSMB_Slow_to_SOM_Fast`                                    | `"part_smb_slow_to_som_fast": 0.61`                         |
| `part_som_fast_to_som_slow`             | number | kg kg-1           | Fraction of decomposed fast SOM transferred to the slow SOM pool                                                                                                                                                  | `PartSOM_Fast_to_SOM_Slow`                                    | `"part_som_fast_to_som_slow": 0.3`                          |
| `part_som_to_smb_fast`                  | number | kg kg-1           | Fraction of initial soil organic carbon assigned to the fast microbial biomass pool during pool initialization                                                                                                    | `PartSOM_to_SMB_Fast`                                         | `"part_som_to_smb_fast": 0.0002`                            |
| `part_som_to_smb_slow`                  | number | kg kg-1           | Fraction of initial soil organic carbon assigned to the slow microbial biomass pool during pool initialization                                                                                                    | `PartSOM_to_SMB_Slow`                                         | `"part_som_to_smb_slow": 0.015`                             |
| `smb_fast_death_rate_standard`          | number | d-1               | Standard death rate coefficient of the fast microbial biomass pool                                                                                                                                                | `SMB_FastDeathRateStandard`                                   | `"smb_fast_death_rate_standard": [0.12, "d-1"]`             |
| `smb_fast_maint_rate_standard`          | number | d-1               | Standard maintenance respiration rate of the fast microbial biomass pool                                                                                                                                          | `SMB_FastMaintRateStandard`                                   | `"smb_fast_maint_rate_standard": [0.01, "d-1"]`             |
| `smb_slow_death_rate_standard`          | number | d-1               | Standard death rate coefficient of the slow microbial biomass pool                                                                                                                                                | `SMB_SlowDeathRateStandard`                                   | `"smb_slow_death_rate_standard": [0.0054, "d-1"]`           |
| `smb_slow_maint_rate_standard`          | number | d-1               | Standard maintenance respiration rate of the slow microbial biomass pool                                                                                                                                          | `SMB_SlowMaintRateStandard`                                   | `"smb_slow_maint_rate_standard": [0.001, "d-1"]`            |
| `smb_utilization_efficiency`            | number | 0-1               | Fraction of eligible carbon from dead microbial biomass that is incorporated into the fast SMB pool. The remainder contributes to respiration.                                                                    | `SMB_UtilizationEfficiency`                                   | `"smb_utilization_efficiency": [0.43, "0-1"]`               |
| `som_fast_decomposition_coeff_standard` | number | d-1               | Standard decomposition rate coefficient for the fast SOM pool. Temperature and moisture response factors are applied during simulation.                                                                           | `SOM_FastDecCoeffStandard`, `som_fast_dec_coeff_standard`     | `"som_fast_decomposition_coeff_standard": [8.6e-05, "d-1"]` |
| `som_fast_utilization_efficiency`       | number | 0-1               | Fraction of the decomposed fast SOM carbon not transfered to slow SOM that is incorporated into slow microbial biomass                                                                                            | `SOM_FastUtilizationEfficiency`                               | `"som_fast_utilization_efficiency": 0.35`                   |
| `som_slow_decomposition_coeff_standard` | number | d-1               | Standard decomposition rate coefficient for the slow SOM pool. Temperature and moisture response factors are applied during simulation.                                                                           | `SOM_SlowDecCoeffStandard`, `som_slow_dec_coeff_standard`     | `"som_slow_decomposition_coeff_standard": [1.3e-05, "d-1"]` |
| `som_slow_utilization_efficiency`       | number | 0-1               | Fraction of decomposed slow SOM carbon incorporated into slow microbial biomass                                                                                                                                   | `SOM_SlowUtilizationEfficiency`                               | `"som_slow_utilization_efficiency": 0.49`                   |
| `specific_anaerobic_denitrification`    | number | gN gC-1           | Potential anaerobic denitrification relative to microbial CO2-C production                                                                                                                                        | `SpecAnaerobDenitrification`, `spec_anaerob_denitrification`  | `"specific_anaerobic_denitrification": [0.1, "gN gC-1"]`    |
| `transport_rate_coeff`                  | number | d-1               | Maximum fraction of the nitrate pool that can be consumed by denitrification per day in the standard denitrification model. Despite its name, it does not transport dissolved organic matter between soil layers. | `TransportRateCoeff`                                          | `"transport_rate_coeff": [0.1, "d-1"]`                      |

______________________________________________________________________

## Decomposition-response compatibility switches

Three switches choose between the current decomposition responses (Kaiteew et al.) and the older ones. All three are on by default.

| Format 2 name                              | Value      | Unit | Description                                                                                                                    | MONICA 3 name                                                                                                                 | Example (format 2) |
| ------------------------------------------ | ---------- | ---- | ------------------------------------------------------------------------------------------------------------------------------ | ----------------------------------------------------------------------------------------------------------------------------- | ------------------ |
| `use_kaiteew_temperature_on_decomposition` | true/false |      | Enables the current empirical temperature response. If `false`, the legacy temperature response is used.                       | `__enable_kaiteew_TempOnDecompostion__`, `enable_kaiteew_temp_on_decompostion`, `enable_kaiteew_temperature_on_decomposition` |                    |
| `use_kaiteew_moisture_on_decomposition`    | true/false |      | Enables the current water-filled pore space decomposition response. If `false`, the legacy pF-based moisture response is used. | `__enable_kaiteew_MoistOnDecompostion__`, `enable_kaiteew_moist_on_decompostion`, `enable_kaiteew_moisture_on_decomposition`  |                    |
| `use_kaiteew_clay_on_decomposition`        | true/false |      | Enables the current sigmoid clay response. If `false`, the legacy threshold response is used.                                  | `__enable_kaiteew_ClayOnDecompostion__`, `enable_kaiteew_clay_on_decompostion`, `enable_kaiteew_clay_on_decomposition`        |                    |

### Mineral nitrogen as rates (MONICA 4)

| Format 2 name            | Value      | Unit | Description                                                                                                                                                                                            | MONICA 3 name                           | Example (format 2) |
| ------------------------ | ---------- | ---- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ | --------------------------------------- | ------------------ |
| `use_mineral_n_as_rates` | true/false |      | New in MONICA 4, off by default (= MONICA 3). Computes the soil mineral nitrogen transformations as rates on the day's state, limited explicitly, instead of applying them one after another in place. | `MineralNAsRates`, `mineral_n_as_rates` |                    |

______________________________________________________________________

## Optional STICS nitrogen parameters

The optional `stics` object (`parameters.soil_organic.stics`) configures alternative nitrification, denitrification, and N2O calculations.

The three processes are selected independently:

- `use_nit` selects STICS nitrification
- `use_denit` selects STICS denitrification
- `use_n2o` selects STICS N2O calculation

When a switch is `false`, MONICA uses its standard implementation for that process.

### Process switches and option codes

| Format 2 name            | Value        | Unit | Description                                                                                                                            | MONICA 3 name | Example (format 2)            |
| ------------------------ | ------------ | ---- | -------------------------------------------------------------------------------------------------------------------------------------- | ------------- | ----------------------------- |
| `use_n2o`                | true/false   |      | Enables the STICS calculation of N2O from nitrificaiton and denitrification                                                            |               | `"use_n2o": false`            |
| `use_nit`                | true/false   |      | Enables the STICS nitrification                                                                                                        |               | `"use_nit": false`            |
| `use_denit`              | true/false   |      | Enables the STICS denitrification                                                                                                      |               | `"use_denit": false`          |
| `code_vnit`              | whole number |      | Selects the potential nitrification formulation: `1` = linear fraction using `fnx`; `2` = Michaelis-Menten using `vnitmax` and `kamm`. |               | `"code_vnit": 1`              |
| `code_tnit`              | whole number |      | Selects the nitrification temperature response: `1` = piecewise linear; `2` = Gaussian                                                 |               | `"code_tnit": 2`              |
| `code_rationit`          | whole number |      | Selects the nitrification N2O ratio: `1` = constant `rationit`; `2` = WFPS-dependent ratio                                             |               | `"code_rationit": 2`          |
| `code_hourly_wfps_nit`   | whole number |      | Compatibility option for hourly nitrification WFPS handling. Currently parsed but not used by the active calculation.                  |               | `"code_hourly_wfps_nit": 2`   |
| `code_pdenit`            | whole number |      | Selects potential denitrification: `1` = constant `vpotdenit`; `2` = soil organic carbon response.                                     |               | `"code_pdenit": 1`            |
| `code_ratiodenit`        | whole number |      | Selects the denitrification N2O ratio: `1` = constant `ratiodenit`; `2` = pH-, WFPS-, and nitrate-dependent ratio.                     |               | `"code_ratiodenit": 2`        |
| `code_hourly_wfps_denit` | whole number |      | Compatibility option for hourly denitrification WFPS handling. Currently parsed but not used by the active calculation.                |               | `"code_hourly_wfps_denit": 2` |

### STICS nitrification parameters

| Format 2 name   | Value  | Unit          | Description                                                                                                                                                                | MONICA 3 name            | Example (format 2)                  |
| --------------- | ------ | ------------- | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ------------------------ | ----------------------------------- |
| `hminn`         | number | 0-1 *(guess)* | Multiplier of field capacity used to construct the lower WFPS threshold for nitrification                                                                                  |                          | `"hminn": 0.3`                      |
| `hoptn`         | number | 0-1 *(guess)* | Multiplier of field capacity used to construct the beginning of the optimal WFPS range. The response remains optimal up to field capacity and decreases toward saturation. |                          | `"hoptn": 0.9`                      |
| `phminnit`      | number | 1             | pH at or below which the nitrification pH response is zero                                                                                                                 | `pHminnit`, `ph_min_nit` | `"phminnit": 4.0`                   |
| `phmaxnit`      | number | 1             | pH at or above which the nitrification pH response reaches one                                                                                                             | `pHmaxnit`, `ph_max_nit` | `"phmaxnit": 7.2`                   |
| `nh4_min`       | number | mgN kg-1      | Residual ammonium content excluded from nitrification                                                                                                                      |                          | `"nh4_min": [1.0, "mgN kg-1"]`      |
| `fnx`           | number | d-1           | Fraction of ammonium above `nh4_min` nitrified per day when `code_vnit = 1`                                                                                                |                          | `"fnx": [0.8, "1/day"]`             |
| `vnitmax`       | number | mgN kg-1 d-1  | Maximum nitrification rate when `code_vnit = 2`                                                                                                                            |                          | `"vnitmax": [27.3, "mgN kg-1 d-1"]` |
| `kamm`          | number | mgN L-1       | Ammonium half-saturation constant when `code_vnit = 2`                                                                                                                     | `Kamm`                   | `"kamm": [24, "mgN L-1"]`           |
| `tnitmin`       | number | °C            | Lower temperature boundary of the piecewise-linear response used when `code_tnit = 1`                                                                                      |                          | `"tnitmin": [5.0, "°C"]`            |
| `tnitopt`       | number | °C            | Beginning of the optimal-temperature plateau when `code_tnit = 1`                                                                                                          |                          | `"tnitopt": [30.0, "°C"]`           |
| `tnitop2`       | number | °C            | End of the optimal-temperature plateau when `code_tnit = 1`                                                                                                                |                          | `"tnitop2": [35.0, "°C"]`           |
| `tnitmax`       | number | °C            | Upper temperature boundary above which the piecewise-linear response is zero                                                                                               |                          | `"tnitmax": [58.0, "°C"]`           |
| `tnitopt_gauss` | number | °C            | Optimum temperature of the Gaussian nitrification response used when `code_tnit = 2`                                                                                       |                          | `"tnitopt_gauss": [32.5, "°C"]`     |
| `scale_tnitopt` | number | °C            | Width parameter of the Gaussian nitrification temperature response                                                                                                         |                          | `"scale_tnitopt": [16.0, "°C"]`     |
| `rationit`      | number | 0-1           | Constant fraction of nitrified N emitted as N₂O when `code_rationit = 1`                                                                                                   |                          | `"rationit": 0.0016`                |

### STICS denitrification parameters

| Format 2 name               | Value  | Unit         | Description                                                                                                                  | MONICA 3 name            | Example (format 2)                        |
| --------------------------- | ------ | ------------ | ---------------------------------------------------------------------------------------------------------------------------- | ------------------------ | ----------------------------------------- |
| `wfpsc`                     | number | 0-1          | WFPS threshold at or below which the denitrification moisture response is zero                                               |                          | `"wfpsc": 0.62`                           |
| `tdenitopt_gauss`           | number | °C           | Optimum temperature of the Gaussian denitrification response                                                                 |                          | `"tdenitopt_gauss": [47, "°C"]`           |
| `scale_tdenitopt`           | number | °C           | Width parameter of the Gaussian denitrification temperature response                                                         |                          | `"scale_tdenitopt": [25, "°C"]`           |
| `kd`                        | number | mgN L-1      | Nitrate half-saturation constant in the denitrification response                                                             | `Kd`                     | `"kd": [148, "mgN L-1"]`                  |
| `k_desat`                   | number | d-1          | Compatibility parameter associated with desaturation. It is parsed but is not used by the current calculation.               |                          | `"k_desat": [3.0, "1/day"]`               |
| `organic_carbon_min_pdenit` | number | kgC kg-1     | Soil organic carbon value corresponding to `min_pdenit` when `code_pdenit = 2`.                                              | `cmin_pdenit`            | `"organic_carbon_min_pdenit": [1.0, "%"]` |
| `organic_carbon_max_pdenit` | number | kgC kg-1     | Soil organic carbon value corresponding to `max_pdenit` when `code_pdenit = 2`.                                              | `cmax_pdenit`            | `"organic_carbon_max_pdenit": [6.0, "%"]` |
| `min_pdenit`                | number | mgN kg-1 d-1 | Lower potential-denitrification rate used by the organic-carbon response.                                                    |                          | `"min_pdenit": [1.0, "mgN kg-1 d-1"]`     |
| `max_pdenit`                | number | mgN kg-1 d-1 | Upper potential-denitrification rate used by the organic-carbon response.                                                    |                          | `"max_pdenit": [20.0, "mgN kg-1 d-1"]`    |
| `vpotdenit`                 | number | kgN ha-1 d-1 | Constant potential-denitrification parameter selected when `code_pdenit = 1`                                                 |                          | `"vpotdenit": [2.0, "kg N/ha/day"]`       |
| `profdenit`                 | number | cm           | Configured denitrification depth. It is parsed but is not currently used to restrict the active denitrification calculation. |                          | `"profdenit": [20, "cm"]`                 |
| `phminden`                  | number | 1            | Lower pH breakpoint of the STICS denitrification N2O-fraction response used when `code_ratiodenit = 2`                       | `pHminden`, `ph_min_den` | `"phminden": 5.6`                         |
| `phmaxden`                  | number | 1            | Upper pH breakpoint at which the pH contribution to the denitrification N2O fraction reaches zero                            | `pHmaxden`, `ph_max_den` | `"phmaxden": 9.2`                         |
| `ratiodenit`                | number | 0-1          | Constant fraction of denitrified N emitted as N2O when `code_ratiodenit = 1`                                                 |                          | `"ratiodenit": 0.2`                       |

______________________________________________________________________

## Example: `general/soil-organic.json`

```
{
  "q10_factor": 3.15,
  "temperature_decomposition_optimal": [38.2, "°C"],
  "moisture_decomposition_optimal": [0.45, "0-1"],
  "aom_fast_max_c_to_n": 1000,
  "aom_fast_utilization_efficiency": 0.27,
  "aom_slow_utilization_efficiency": 0.16,
  "activation_energy": 41000,
  "ammonia_oxidation_rate_coeff_standard": [0.1, "d-1"],
  "atmospheric_resistance": [0.0025, "s m-1"],
  "cn_ratio_smb": 6.7,
  "denit1": 0.2,
  "denit2": 0.8,
  "denit3": 0.9,
  "hydrolysis_km": 0.00334,
  "hydrolysis_p1": 4.259e-12,
  "hydrolysis_p2": 1.408e-12,
  "immobilization_rate_coeff_nh4": [0.5, "d-1"],
  "immobilization_rate_coeff_no3": [0.5, "d-1"],
  "inhibitor_nh3": [1, "kg N m-3"],
  "limit_clay_effect": [0.25, "kg kg-1"],
  "max_mineralization_depth": 0.4,
  "n2o_production_rate": [0.015, "d-1"],
  "nitrite_oxidation_rate_coeff_standard": [0.2, "d-1"],
  "part_smb_fast_to_som_fast": 0.66,
  "part_smb_slow_to_som_fast": 0.61,
  "part_som_fast_to_som_slow": 0.3,
  "part_som_to_smb_fast": 0.0002,
  "part_som_to_smb_slow": 0.015,
  "smb_fast_death_rate_standard": [0.12, "d-1"],
  "smb_fast_maint_rate_standard": [0.01, "d-1"],
  "smb_slow_death_rate_standard": [0.0054, "d-1"],
  "smb_slow_maint_rate_standard": [0.001, "d-1"],
  "smb_utilization_efficiency": [0.43, "0-1"],
  "som_fast_decomposition_coeff_standard": [8.6e-05, "d-1"],
  "som_fast_utilization_efficiency": 0.35,
  "som_slow_decomposition_coeff_standard": [1.3e-05, "d-1"],
  "som_slow_utilization_efficiency": 0.49,
  "specific_anaerobic_denitrification": [0.1, "gN gC-1"],
  "transport_rate_coeff": [0.1, "d-1"],
  "stics": {
    "use_n2o": false,
    "use_nit": false,
    "use_denit": false,
    "code_vnit": 1,
    "code_tnit": 2,
    "code_rationit": 2,
    "code_hourly_wfps_nit": 2,
    "code_pdenit": 1,
    "code_ratiodenit": 2,
    "code_hourly_wfps_denit": 2,
    "hminn": 0.3,
    "hoptn": 0.9,
    "phminnit": 4.0,
    "phmaxnit": 7.2,
    "nh4_min": [1.0, "mgN kg-1"],
    "phminden": 5.6,
    "phmaxden": 9.2,
    "wfpsc": 0.62,
    "tdenitopt_gauss": [47, "°C"],
    "scale_tdenitopt": [25, "°C"],
    "kd": [148, "mgN L-1"],
    "k_desat": [3.0, "1/day"],
    "fnx": [0.8, "1/day"],
    "vnitmax": [27.3, "mgN kg-1 d-1"],
    "kamm": [24, "mgN L-1"],
    "tnitmin": [5.0, "°C"],
    "tnitopt": [30.0, "°C"],
    "tnitop2": [35.0, "°C"],
    "tnitmax": [58.0, "°C"],
    "tnitopt_gauss": [32.5, "°C"],
    "scale_tnitopt": [16.0, "°C"],
    "rationit": 0.0016,
    "organic_carbon_min_pdenit": [1.0, "%"],
    "organic_carbon_max_pdenit": [6.0, "%"],
    "min_pdenit": [1.0, "mgN kg-1 d-1"],
    "max_pdenit": [20.0, "mgN kg-1 d-1"],
    "ratiodenit": 0.2,
    "profdenit": [20, "cm"],
    "vpotdenit": [2.0, "kg N/ha/day"]
  }
}
```

In a document the set is `parameters.soil_organic`, given in full, as an include or as an include with some values changed:

```
"parameters": {
  "soil_organic": {"include": "general/soil-organic.json", "override": {"q10_factor": 2.9}}
}
```
