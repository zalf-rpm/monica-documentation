# Simulation parameters

The simulation parameters switch the crop's responses on and off and configure MONICA's automatic management: automatic irrigation and the automatic Nmin fertilization. They are the set `parameters.simulation` of a format 2 document. In MONICA 3 they were top-level keys of `sim.json` (`NitrogenResponseOn`, `UseAutomaticIrrigation`, ...); MONICA 4 still reads those names, with a warning.

The simulation's dates (`run.start`, `run.end`) and the soil layers (`site.number_of_layers`, `site.layer_thickness`) are not part of this set in format 2; see [Run and climate](https://zalf-rpm.github.io/monica-documentation/latest/user_guide/configuration/run_and_climate/index.md) and [Site and soil](https://zalf-rpm.github.io/monica-documentation/latest/user_guide/configuration/site_and_soil/index.md).

```
"parameters": {
  "simulation": {
    "use_secondary_yields": true,
    "use_nitrogen_response": true,
    "use_water_deficit_response": true,
    "use_emergence_moisture_control": true,
    "use_emergence_flooding_control": true,

    // MONICA's automatic irrigation
    "use_automatic_irrigation": false,
    "automatic_irrigation_parameters": {
      "irrigation_parameters": {
        "nitrate_concentration": [0, "mg dm-3"],
        "sulfate_concentration": [0, "mg dm-3"]
      },
      "amount": [17, "mm"],
      "trigger_below_nfc": 0.35
    },

    // automatic fertilizing via the Nmin method
    "use_n_min_fertilizing": false,
    "n_min_parameters": {"min": 40, "max": 120, "delay": 10},
    "n_min_fertilizer": "AN", // an id in library.mineral_fertilizers
    "n_min_fertilizing_doy": 89
  }
}
```

(from the example `Hohenfinow2-single-run/hohenfinow2.jsonc` of the release package)

______________________________________________________________________

## Switches and settings

| Format 2 name                     | Value        | Default             | Description                                                                                                                                                                                                                                                                                                                       | MONICA 3 name                     |
| --------------------------------- | ------------ | ------------------- | --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | --------------------------------- |
| `use_nitrogen_response`           | true/false   | `true`              | Whether nitrogen availability affects crop growth. When enabled, nitrogen shortage can reduce crop development and biomass growth. When disabled, crop growth is not reduced by nitrogen stress, but nitrogen uptake and soil nitrogen processes remain active.                                                                   | `NitrogenResponseOn`              |
| `use_water_deficit_response`      | true/false   | `true`              | Whether water availability affects crop growth. When enabled, water deficit can reduce crop growth. When disabled, crop growth is not reduced by water stress, but soil water calculations, transpiration, and water uptake remain active.                                                                                        | `WaterDeficitResponseOn`          |
| `use_emergence_moisture_control`  | true/false   | `true`              | Whether topsoil moisture restricts crop emergence. When enabled, emergence progresses only if the topsoil is neither too dry nor above field capacity.                                                                                                                                                                            | `EmergenceMoistureControlOn`      |
| `use_emergence_flooding_control`  | true/false   | `true`              | Whether standing surface water restricts crop emergence. When enabled, emergence progresses only if the surface water storage is below 0.001 mm.                                                                                                                                                                                  | `EmergenceFloodingControlOn`      |
| `use_frost_kill`                  | true/false   | `true`              | Whether frost damage affects crop growth. When enabled, exposure below the crop's lethal temperature threshold progressively reduces assimilation.                                                                                                                                                                                | `FrostKillOn`                     |
| `use_secondary_yields`            | true/false   | `true`              | Whether secondary yields are removed from the harvest residues. When enabled, both primary and secondary yields are excluded from the residue biomass; when disabled, only the primary yield is, and the secondary yield's biomass stays in the residues.                                                                         | `UseSecondaryYields`              |
| `use_automatic_irrigation`        | true/false   | `false`             | Enables MONICA's automatic irrigation, configured by `automatic_irrigation_parameters` (below).                                                                                                                                                                                                                                   | `UseAutomaticIrrigation`          |
| `automatic_irrigation_parameters` | object       |                     | The automatic irrigation (below).                                                                                                                                                                                                                                                                                                 | `AutoIrrigationParams`            |
| `use_n_min_fertilizing`           | true/false   | `false`             | Enables the automatic Nmin fertilization, configured by `n_min_parameters`, `n_min_fertilizer` and `n_min_fertilizing_doy` (below).                                                                                                                                                                                               | `UseNMinMineralFertilisingMethod` |
| `n_min_parameters`                | object       |                     | The limits of the Nmin fertilization (below).                                                                                                                                                                                                                                                                                     | `NMinUserParams`                  |
| `n_min_fertilizer`                | object or id |                     | The mineral fertilizer of the Nmin fertilization: an id of `library.mineral_fertilizers`, or a [mineral fertilizer](https://zalf-rpm.github.io/monica-documentation/latest/parameters/management_parameters/mineral_fertilizer_parameters/index.md) set inline.                                                                   | `NMinFertiliserPartition`         |
| `n_min_fertilizing_doy`           | whole number |                     | For winter crops, the day of the year on which the Nmin fertilization is calculated.                                                                                                                                                                                                                                              | `JulianDayAutomaticFertilising`   |
| `evapotranspiration_method`       | text         | `"Penman-Monteith"` | `"FAO-56-Dual"` switches to the FAO-56 dual crop coefficient method, which partitions evapotranspiration into soil evaporation and transpiration. Its options are in the [soil moisture parameters](https://zalf-rpm.github.io/monica-documentation/latest/parameters/soil_parameters/soil_moisture_parameters/#new-in-monica-4). | `evapotranspiration-method`       |
| `use_automatic_harvest_trigger`   | true/false   | `false`             | Read, but not used by MONICA. Automatic harvests are `AutomaticHarvest` worksteps.                                                                                                                                                                                                                                                | `UseAutomaticHarvestTrigger`      |
| `serialized_state`                | object       |                     | Saving the model's state at the end of a run and continuing or starting from a saved state (below).                                                                                                                                                                                                                               | `serializedMonicaState`           |

______________________________________________________________________

## Automatic irrigation

`use_automatic_irrigation` switches the automatic irrigation on, `automatic_irrigation_parameters` configures it. (An `AutomaticIrrigation` workstep does the same for a part of a rotation; its `parameters` have the same keys.)

When `amount` is greater than zero, MONICA applies that fixed amount; otherwise `fill_to_nfc` refills the layers down to `critical_moisture_depth` to that fraction of the plant-available water capacity (nFC). The same depth is used to calculate the trigger.

Irrigation is possible only while a crop is growing and its temperature sum lies within the inclusive range `heat_sum_irrigation_start` to `heat_sum_irrigation_end` of the crop's [cultivar parameters](https://zalf-rpm.github.io/monica-documentation/latest/parameters/crop_parameters/cultivar_parameters/index.md). `start_date` and `end_date` restrict it further to a range of dates.

| Format 2 name                        | Value        | Unit | Default | Description                                                                                                                 | MONICA 3 name                                                   |
| ------------------------------------ | ------------ | ---- | ------- | --------------------------------------------------------------------------------------------------------------------------- | --------------------------------------------------------------- |
| `start_date`                         | date         |      | unset   | First possible irrigation date.                                                                                             | `startDate`                                                     |
| `end_date`                           | date         |      | unset   | Last possible irrigation date.                                                                                              | `endDate`, `stopDate`                                           |
| `amount`                             | number       | mm   | unset   | Fixed irrigation amount. When greater than zero, `fill_to_nfc` is ignored.                                                  | `amount`                                                        |
| `fill_to_nfc`                        | number       | 0-1  | unset   | Refill target, a fraction of the nFC, used when no positive `amount` is given.                                              | `set_to_%nFC` (in percent)                                      |
| `trigger_below_nfc`                  | number       | 0-1  | unset   | Irrigate when the plant-available water is at or below this fraction of the nFC. Required: without it nothing is irrigated. | `threshold` (a fraction), `trigger_if_nFC_below_%` (in percent) |
| `critical_moisture_depth`            | number       | m    | `0.3`   | Depth over which the plant-available water is evaluated; in refill mode also the layers that are refilled.                  | `calc_nFC_until_depth_m`                                        |
| `min_days_between_irrigation_events` | whole number | d    | `0`     | Read, but not used by MONICA.                                                                                               | `minDaysBetweenIrrigationEvents`                                |
| `irrigation_parameters`              | object       |      |         | The irrigation water (below).                                                                                               | `irrigationParameters`                                          |

The irrigation water, `irrigation_parameters` (the same object is the `parameters` of an `Irrigation` workstep):

| Format 2 name           | Value      | Unit   | Default | Description                                                                                                                         | MONICA 3 name          |
| ----------------------- | ---------- | ------ | ------- | ----------------------------------------------------------------------------------------------------------------------------------- | ---------------------- |
| `nitrate_concentration` | number     | mg L-1 | `0`     | Nitrate concentration of the irrigation water.                                                                                      | `nitrateConcentration` |
| `sulfate_concentration` | number     | mg L-1 | `0`     | Sulfate concentration of the irrigation water. Currently not used by MONICA.                                                        | `sulfateConcentration` |
| `is_drip_irrigation`    | true/false |        | `false` | FAO-56 dual Kc only: drip irrigation, whose wetted fraction is reduced by the crop's soil cover (FAO-56 §8.3) on days without rain. | `isDripIrrigation`     |
| `fw`                    | number     | 0-1    |         | FAO-56 dual Kc only: the fraction of the soil surface wetted by the irrigation, for the soil evaporation.                           | `fw`                   |

Percent and fractions

In format 2 `fill_to_nfc` and `trigger_below_nfc` are fractions: `0.5` is half the nFC. A percentage is written `[50, "%"]`. The MONICA 3 names `set_to_%nFC` and `trigger_if_nFC_below_%` were percentages; MONICA 4 reads them as such.

### Fixed amount irrigation

```
"simulation": {
  "use_automatic_irrigation": true,
  "automatic_irrigation_parameters": {
    "start_date": "2024-05-01",
    "end_date": "2024-08-31",
    "amount": [17, "mm"],
    "trigger_below_nfc": [50, "%"],
    "critical_moisture_depth": [30, "cm"]
  }
}
```

This applies 17 mm whenever the plant-available water in the first 0.3 m is at or below 50 % of the nFC, from 1 May through 31 August.

### Refill irrigation

```
"simulation": {
  "use_automatic_irrigation": true,
  "automatic_irrigation_parameters": {
    "irrigation_parameters": {"nitrate_concentration": [10, "mg L-1"]},
    "trigger_below_nfc": 0.5,
    "fill_to_nfc": 1.0,
    "critical_moisture_depth": 0.5
  }
}
```

This refills the first 0.5 m to field capacity whenever the plant-available water over that depth is at or below 50 %. The irrigation water contains 10 mg L-1 nitrate.

______________________________________________________________________

## Automatic Nmin fertilization

`use_n_min_fertilizing` switches it on. MONICA calculates a fertilizer recommendation from crop-specific nitrogen targets (the species' `target_n30`, `target_n_sampling_depth`, `sampling_depth`) and the mineral nitrogen already in the soil.

- For non-winter crops, MONICA calculates it when the crop is sown.
- For winter crops, on the day of the year `n_min_fertilizing_doy`, provided the crop is present on that day.

`n_min_parameters`:

| Format 2 name | Value        | Unit     | Description                                               | MONICA 3 name |
| ------------- | ------------ | -------- | --------------------------------------------------------- | ------------- |
| `min`         | number       | kgN ha-1 | Minimum fertilizer requirement: smaller ones are skipped. | `min`         |
| `max`         | number       | kgN ha-1 | Maximum amount applied at once.                           | `max`         |
| `delay`       | whole number | d        | Delay before the amount above `max` is applied.           | `delayInDays` |

With `{"min": 40, "max": 120, "delay": 10}`, calculated requirements below 40 kgN ha-1 are skipped, up to 120 kgN ha-1 is applied at once, and any surplus 10 days later. If the topsoil is wetter than field capacity, the calculation is postponed.

`n_min_fertilizer` is the fertilizer, as an id of the library or inline:

```
"library": {"mineral_fertilizers": {"AN": {"include": "mineral-fertilizers/AN.json"}}},
"parameters": {
  "simulation": {
    "use_n_min_fertilizing": true,
    "n_min_parameters": {"min": 40, "max": 120, "delay": 10},
    "n_min_fertilizer": "AN",
    // or inline:
    // "n_min_fertilizer": {"id": "my AN", "name": "my own ammonium nitrate", "urea": 0, "nh4": 0.5, "no3": 0.5},
    "n_min_fertilizing_doy": 89
  }
}
```

______________________________________________________________________

## Saving and loading the model state

`serialized_state` configures saving MONICA's complete state - at the end of a run or on any days during it - and continuing it in another run (e.g. day by day with a weather forecast) or starting other runs from it (e.g. a spin-up run whose end state starts the scenario runs).

The state is a JSON file of MONICA 4's own (not MONICA 3's Cap'n Proto state; MONICA 3's state files can't be loaded). It holds the model (soil, crop, the modules' state, the climate of the last days) and the run around it: where the crop rotation is, what the worksteps have recorded (an automatic sowing's window, an automatic irrigation that is done) and the outputs not finished yet (this year's row, the current crop's). So a run can be saved on any day - between crops, mid-season, in a sowing window - and a run that loads the state continues the day after the saved one exactly as one run straight through would. The loading run must be the saved run's simulation (the same crop rotation and worksteps, otherwise an error); its climate may start earlier (the days up to the saved one are skipped).

During a run, `save.at` saves at the end of the days it names: dates (`"1995-06-15"`), patterns as for [output events](https://zalf-rpm.github.io/monica-documentation/latest/user_guide/configuration/outputs/index.md) (`"xxxx-12-31"`: every year's end, `"xxxx-xx-01"`: every month's first day) and events (`"Harvest"`, `"Sowing"`, ...). Always at the end of the day, after the worksteps and the outputs, so that a run can continue the state exactly; saving changes nothing in the run. `{date}` in `save.path` is replaced by the day; with several days (or a pattern, an event, or `at_end` too) the path must have it - otherwise the states would overwrite each other, which is an error. A state is about 100-250 KB, so daily snapshots over 30 years are some GB. A path ending in `.gz` (`"states/state-{date}.json.gz"`) writes the state as gzip, about 7 times smaller (25-40 KB; any gzip tool reads it, e.g. `zcat` or Python's `gzip`); loading recognises a gzip file by itself. The [`SaveState` workstep](https://zalf-rpm.github.io/monica-documentation/latest/user_guide/configuration/rotations_and_worksteps/#savestate) saves from within the crop rotation (MONICA 3's `SaveMonicaState`).

With `load.model_only` only the model is taken: the run starts at its own first climate day (give it the climate from the day after the saved one) and its crop rotation anew - for a spin-up continued by scenarios with other crop rotations. With soil temperature modules, give `tav` and `tamp` with the climate: otherwise they are calculated from each run's climate period, and two shorter runs differ from one long one.

| Key                                                | Value         | Unit | Description                                                                                                              | MONICA 3 name                           |
| -------------------------------------------------- | ------------- | ---- | ------------------------------------------------------------------------------------------------------------------------ | --------------------------------------- |
| `save.at_end`                                      | true/false    |      | Save the state at the end of the run.                                                                                    | `atEnd`                                 |
| `save.path`                                        | text          |      | The file to save it to. `{date}` is replaced by the saved day. Ending in `.gz`: gzip.                                    | `path`                                  |
| `save.at`                                          | list of texts |      | The days to save at the end of, during the run: dates, patterns (`"xxxx-12-31"`), events (`"Harvest"`). MONICA 4 only.   |                                         |
| `save.to_json`                                     | true/false    |      | Save as JSON (MONICA 3: instead of the binary Cap'n Proto form; MONICA 4 always saves JSON).                             | `toJson`                                |
| `save.no_of_previous_days_serialized_climate_data` | whole number  | d    | How many days of climate data before the end to save with it.                                                            | `noOfPreviousDaysSerializedClimateData` |
| `load.at_start`                                    | true/false    |      | Start from a saved state.                                                                                                | `atStart`                               |
| `load.path`                                        | text          |      | The file to load it from.                                                                                                | `path`                                  |
| `load.from_json`                                   | true/false    |      | The file is JSON.                                                                                                        | `fromJson`                              |
| `load.model_only`                                  | true/false    |      | Only the model, not the saved run (its crop rotation, worksteps, outputs): the crop rotation starts anew. MONICA 4 only. | `modelOnly`                             |
