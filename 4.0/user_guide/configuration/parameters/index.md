# Model parameters

The `parameters` section holds MONICA's parameter sets:

| Set                | What it controls                                                                                                                         | MONICA 3                                | Reference                                                                                                                                             |
| ------------------ | ---------------------------------------------------------------------------------------------------------------------------------------- | --------------------------------------- | ----------------------------------------------------------------------------------------------------------------------------------------------------- |
| `simulation`       | which processes are simulated, automatic irrigation and fertilization, the evapotranspiration method, saving and loading the model state | `sim.json` (most top-level keys)        | [Simulation parameters](https://zalf-rpm.github.io/monica-documentation/latest/parameters/general_parameters/simulation_parameters/index.md)          |
| `crop_module`      | general crop growth parameters and switches, intercropping                                                                               | `crop.json` `CropParameters`            | [Crop module parameters](https://zalf-rpm.github.io/monica-documentation/latest/parameters/general_parameters/crop_parameters/index.md)               |
| `environment`      | CO2, O3, groundwater course, leaching depth, wind measurement height                                                                     | `site.json` `EnvironmentParameters`     | [Environment parameters](https://zalf-rpm.github.io/monica-documentation/latest/parameters/general_parameters/environment_parameters/index.md)        |
| `soil_moisture`    | water balance, evaporation, snow                                                                                                         | `site.json` `SoilMoistureParameters`    | [Soil moisture parameters](https://zalf-rpm.github.io/monica-documentation/latest/parameters/soil_parameters/soil_moisture_parameters/index.md)       |
| `soil_organic`     | organic matter turnover, nitrification, denitrification, the STICS N2O module                                                            | `site.json` `SoilOrganicParameters`     | [Soil organic parameters](https://zalf-rpm.github.io/monica-documentation/latest/parameters/soil_parameters/soil_organic_parameters/index.md)         |
| `soil_temperature` | the soil temperature model                                                                                                               | `site.json` `SoilTemperatureParameters` | [Soil temperature parameters](https://zalf-rpm.github.io/monica-documentation/latest/parameters/soil_parameters/soil_temperature_parameters/index.md) |
| `soil_transport`   | nitrate transport                                                                                                                        | `site.json` `SoilTransportParameters`   | [Soil transport parameters](https://zalf-rpm.github.io/monica-documentation/latest/parameters/soil_parameters/soil_transport_parameters/index.md)     |

Each set is an object, an include, or an include with an `override`:

```
"parameters": {
  "simulation": {"use_frost_kill": true},
  "soil_moisture": {"include": "general/soil-moisture.json"},
  "environment": {
    "include": "general/environment.json",
    "override": {"leaching_depth": [1.6, "m"], "atmospheric_co2": 450}
  }
}
```

**A set or a parameter left out is MONICA's default**, and the defaults are the general parameters of monica-parameters (`general/*.json`). So a set needs only the values that differ: `"soil_moisture": {"use_texture_kr": true}` changes one switch and keeps all other soil moisture parameters. See [Left-out parameter sets](https://zalf-rpm.github.io/monica-documentation/latest/user_guide/configuration/overview/#left-out-parameter-sets-are-the-defaults).

______________________________________________________________________

## Switches: `use_...`

A parameter that switches a process or a variant of MONICA on or off is named `use_<process>`, and `true` always means *on*:

```
"simulation": {"use_frost_kill": true, "use_nitrogen_response": false}
```

Properties of things are named `is_...` (`is_winter_crop`, `is_cover_crop`), and options of worksteps and outputs have plain names (`export`, `write_file`).

Old names of the switches

MONICA 3 and earlier versions of format 2 named the switches in several styles: `FrostKillOn`, `frost_kill_on`, `__enable_hourly_FvCB_photosynthesis__`, `enable_...`, `disable_...`, `is_intercropping`, `texture_kr`. All are still read, with a warning. One switch was turned around: `__disable_daily_root_biomass_to_soil__` is now `use_daily_root_biomass_to_soil` with the opposite value (default `true`); the old names are read inverted. The [reference](https://zalf-rpm.github.io/monica-documentation/latest/parameters/format2_reference/index.md) lists every old name.

### Simulation

| Switch                           | Default | When on                                                                                |
| -------------------------------- | ------- | -------------------------------------------------------------------------------------- |
| `use_nitrogen_response`          | `true`  | nitrogen deficiency reduces crop growth                                                |
| `use_water_deficit_response`     | `true`  | water deficit (drought stress) reduces crop growth                                     |
| `use_emergence_moisture_control` | `true`  | emergence is delayed while the topsoil is too dry or too wet                           |
| `use_emergence_flooding_control` | `true`  | emergence is delayed while the soil surface is flooded                                 |
| `use_frost_kill`                 | `true`  | frost can kill the crop                                                                |
| `use_secondary_yields`           | `true`  | the secondary yield (e.g. straw) is exported at harvest                                |
| `use_automatic_irrigation`       | `false` | MONICA irrigates automatically ([below](#automatic-irrigation))                        |
| `use_n_min_fertilizing`          | `false` | MONICA fertilizes by the N-min method ([below](#automatic-fertilization-n-min-method)) |
| `use_automatic_harvest_trigger`  | `false` | read, but not used by the model                                                        |

### Crop module

| Switch                                                  | Default | When on                                                       |
| ------------------------------------------------------- | ------- | ------------------------------------------------------------- |
| `use_root_depth_adjusted_to_soil`                       | `true`  | the maximum rooting depth is adjusted to the soil             |
| `use_daily_root_biomass_to_soil`                        | `true`  | dead root biomass goes to the soil every day                  |
| `use_pasw_root_penetration`                             | `false` | root penetration depends on the plant-available soil water    |
| `use_hourly_fvcb_photosynthesis`                        | `false` | hourly photosynthesis after Farquhar, von Caemmerer and Berry |
| `use_wang_engel_temperature_response_in_phenology`      | `false` | the Wang-Engel temperature response for development           |
| `use_wang_engel_temperature_response_in_photosynthesis` | `false` | the Wang-Engel temperature response for photosynthesis        |
| `use_temperature_response_of_leaf_expansion`            | `false` | leaf expansion responds to temperature                        |
| `use_vernalization_factor_fix`                          | `false` | the corrected vernalization factor                            |

Intercropping (`crop_module.intercropping`) has `use_intercropping`, `use_auto_ph_reduction`, `use_sequential_water_use`, `use_two_way_sync` and `use_shared_water_use`; see [Intercropping](https://zalf-rpm.github.io/monica-documentation/latest/user_guide/configuration/intercropping/index.md) (a research extension).

### Soil moisture

| Switch                             | Default | When on                                                                                                                                                                    |
| ---------------------------------- | ------- | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `use_infiltration_by_depth`        | `false` | the daily infiltration is limited by the free pore space down to `infiltration_depth` (default 0.1 m), not by the top layer's, so it doesn't depend on the layer thickness |
| `use_pond_evaporation_by_coverage` | `false` | standing water on the surface evaporates in place of the soil, with the share of the potential evaporation that reaches the ground                                         |
| `use_dual_kc_without_crop`         | `false` | the FAO-56 dual Kc method also computes the soil evaporation on days without an emerged crop (bare soil)                                                                   |
| `use_texture_kr`                   | `false` | the evaporation reduction coefficient Kr of the dual Kc method from the topsoil's texture (Amazirh et al. 2021) instead of FAO-56's TEW/REW                                |
| `use_hermes_reducer_with_dual_kc`  | `true`  | the HERMES soil moisture reducer also applies to the dual Kc method's soil evaporation                                                                                     |

The last three act only with the dual Kc method (`"evapotranspiration_method": "FAO-56-Dual"` in `simulation`). They are new in MONICA 4 and off by default, so the default results are MONICA 3's. Whether to switch them on is still being evaluated.

Reference

Amazirh, A., Merlin, O., Er-Raki, S., Bouras, E., Chehbouni, A. (2021): Implementing a new texture-based soil evaporation reduction coefficient in the FAO dual crop coefficient method. *Agricultural Water Management* 250, 106827. [doi:10.1016/j.agwat.2021.106827](https://doi.org/10.1016/j.agwat.2021.106827)

### Soil organic

| Switch                                              | Default | When on                                                                                          |
| --------------------------------------------------- | ------- | ------------------------------------------------------------------------------------------------ |
| `use_kaiteew_temperature_on_decomposition`          | `true`  | the temperature response of decomposition after Kaiteew                                          |
| `use_kaiteew_moisture_on_decomposition`             | `true`  | the moisture response of decomposition after Kaiteew                                             |
| `use_kaiteew_clay_on_decomposition`                 | `true`  | the clay effect on decomposition after Kaiteew                                                   |
| `use_mineral_n_as_rates`                            | `false` | the soil mineral N processes as rates with explicit limits instead of in sequence (experimental) |
| `stics.use_nit`, `stics.use_denit`, `stics.use_n2o` | `false` | STICS nitrification, denitrification and N2O emissions                                           |

______________________________________________________________________

## Evapotranspiration method

```
"simulation": {"evapotranspiration_method": "FAO-56-Dual"}
```

| Value                         |                                                                                                                     |
| ----------------------------- | ------------------------------------------------------------------------------------------------------------------- |
| `"Penman-Monteith"` (default) | the reference evapotranspiration times the crop coefficient, split into evaporation and transpiration by soil cover |
| `"FAO-56-Dual"`               | the FAO-56 dual crop coefficient method (basal Kcb for transpiration, Ke for soil evaporation)                      |

Another evapotranspiration model can be plugged in with [Modules](https://zalf-rpm.github.io/monica-documentation/latest/user_guide/configuration/modules/index.md).

______________________________________________________________________

## Automatic irrigation

With `use_automatic_irrigation`, MONICA irrigates whenever the plant-available water in the topsoil falls below a threshold, for the whole simulation. (The [`AutomaticIrrigation` workstep](https://zalf-rpm.github.io/monica-documentation/latest/user_guide/configuration/rotations_and_worksteps/#automaticirrigation) does the same for one cultivation method, with a time or stage window.)

```
"simulation": {
  "use_automatic_irrigation": true,
  "automatic_irrigation_parameters": {
    "amount": [20, "mm"],
    "trigger_below_nfc": 0.4,
    "critical_moisture_depth": [30, "cm"],
    "min_days_between_irrigation_events": 5,
    "irrigation_parameters": {"nitrate_concentration": 0, "sulfate_concentration": 0}
  }
}
```

| Key                                  | Unit | Description                                                                                                                            |
| ------------------------------------ | ---- | -------------------------------------------------------------------------------------------------------------------------------------- |
| `trigger_below_nfc`                  | 0-1  | irrigate when the plant-available water down to `critical_moisture_depth` is at or below this share of the usable field capacity (nFC) |
| `amount`                             | mm   | the amount of each irrigation, or                                                                                                      |
| `fill_to_nfc`                        | 0-1  | instead of `amount`: irrigate up to this share of nFC                                                                                  |
| `critical_moisture_depth`            | m    | the depth over which the available water is evaluated (default 0.3 m)                                                                  |
| `min_days_between_irrigation_events` | d    |                                                                                                                                        |
| `start_date`, `end_date`             | date | the period in which MONICA may irrigate (relative dates `0000-...` work)                                                               |
| `irrigation_parameters`              |      | the water: `nitrate_concentration` [mg L-1], `sulfate_concentration` [mg L-1], `is_drip_irrigation`                                    |

MONICA 3's percent values (`trigger_if_nFC_below_%`, `set_to_%nFC`) are fractions in format 2.

______________________________________________________________________

## Automatic fertilization: N-min method

With `use_n_min_fertilizing`, MONICA fertilizes up to a target amount of mineral nitrogen in the soil:

```
"simulation": {
  "use_n_min_fertilizing": true,
  "n_min_parameters": {"min": 40, "max": 120, "delay": 10},
  "n_min_fertilizer": "AN",
  "n_min_fertilizing_doy": 89
}
```

| Key                            | Unit     | Description                                                                                                                                                              |
| ------------------------------ | -------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------ |
| `n_min_parameters.min`, `.max` | kgN ha-1 | the smallest and the largest application                                                                                                                                 |
| `n_min_parameters.delay`       | d        | days between applications                                                                                                                                                |
| `n_min_fertilizer`             |          | the mineral fertilizer: an id in `library.mineral_fertilizers`, or the fertilizer itself (`{"id": "AN", "name": "ammonium nitrate", "urea": 0, "nh4": 0.5, "no3": 0.5}`) |
| `n_min_fertilizing_doy`        |          | the day of the year of winter crops' application; summer crops are fertilized at sowing                                                                                  |

______________________________________________________________________

## Environment

```
"environment": {
  "atmospheric_co2": 0,          // <= 0: from the RCP pathway
  "rcp": "rcp45",
  "leaching_depth": [1.6, "m"],
  "wind_speed_height": [2, "m"]
}
```

**CO2:** MONICA takes each day's atmospheric CO2 concentration from

1. the climate data's `co2`, if it has one;
1. otherwise `atmospheric_co2_by_year` (`{"1991": 355, "1992": 357}`), if it has the year;
1. otherwise `atmospheric_co2` if it is above 0;
1. otherwise from the date and the pathway `rcp` (`19`, `26`, `34`, `45`, `60`, `70`, `85`; written as `85`, `8.5` or `"rcp85"`).

**O3** in the same way from the climate data's `o3`, `atmospheric_o3_by_year`, or `atmospheric_o3` (no pathway).

**Groundwater:** the groundwater table follows an annual sine curve between `min_groundwater_depth` (reached in `min_groundwater_depth_month`) and `max_groundwater_depth`, six months later. Measured depths in [`site.groundwater_information`](https://zalf-rpm.github.io/monica-documentation/latest/user_guide/configuration/site_and_soil/#measured-groundwater-depths) replace it on their days.

`leaching_depth` is the depth at which leaching and groundwater recharge are evaluated; `time_step` is 1 d.

______________________________________________________________________

## Saving and loading the model state

A run can save its complete state at its end or on any days during it (`save.at`: dates, patterns as `"xxxx-12-31"`, events as `"Harvest"`), and another run can continue it the day after - exactly as one run straight through, also mid-season - or start from it with another crop rotation (`load.model_only`, e.g. after a spin-up):

```
"simulation": {"serialized_state": {
  "save": {"at_end": true, "path": "state.json", "no_of_previous_days_serialized_climate_data": 10},
  // snapshots: "at": ["1995-06-15", "xxxx-12-31"], "path": "states/state-{date}.json.gz" (.gz: gzip)
  "load": {"at_start": false, "path": "state.json", "model_only": false}
}}
```

The details: [Simulation parameters](https://zalf-rpm.github.io/monica-documentation/latest/parameters/general_parameters/simulation_parameters/#saving-and-loading-the-model-state).

______________________________________________________________________

## Parameter sets from monica-parameters

The general sets of [monica-parameters](https://github.com/zalf-rpm/monica-parameters) are in `general/`: `crop.json`, `environment.json`, `soil-moisture.json`, `soil-organic.json`, `soil-temperature.json`, `soil-transport.json`. They are the defaults, so including them changes nothing - include another file (e.g. from `user-parameters/` or your own) to use other values.
