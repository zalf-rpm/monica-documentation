# Library, rotations and worksteps

The management of a simulation is a **rotation**: a list of **cultivation methods**, each a list of **worksteps** (sowing, fertilization, irrigation, tillage, harvest, ...). The crops and fertilizers the worksteps use are kept in the **library** and referred to by an id.

```
"library": {
  "crops": {
    "WR": {
      "is_winter_crop": true,
      "species": {"include": "crops/rye.json"},
      "cultivar": {"include": "crops/rye/winter-rye.json"},
      "residue": {"include": "crop-residues/rye.json"}
    }
  },
  "mineral_fertilizers": {"AN": {"include": "mineral-fertilizers/AN.json"}}
},
"rotation": [
  {"worksteps": [
    {"date": "0000-09-23", "type": "Sowing", "crop": "WR"},
    {"date": "0001-04-03", "type": "MineralFertilization", "amount": [40, "kgN ha-1"], "fertilizer": "AN"},
    {"date": "0001-07-27", "type": "Harvest"}
  ]}
]
```

______________________________________________________________________

## `library`

| Key                   | Entries                                                                                                                                                        |
| --------------------- | -------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `crops`               | crops by id: `{"is_winter_crop", "is_perennial_crop", "species", "cultivar", "residue", "perennial_phase"}`                                                    |
| `mineral_fertilizers` | mineral fertilizers by id: `{"id", "name", "urea", "nh4", "no3"}` (shares of the N)                                                                            |
| `organic_fertilizers` | organic fertilizers by id: their composition and decomposition parameters                                                                                      |
| `outputs`             | output names: name → definition of a column ([Outputs](https://zalf-rpm.github.io/monica-documentation/latest/user_guide/configuration/outputs/#output-names)) |

The ids are free names. A workstep refers to an entry by its id - `"crop": "WR"`, `"fertilizer": "AN"` - and MONICA looks it up in the library section of the kind the workstep expects. Only the entries a rotation uses are read. (In MONICA 3 this was `crops` with `["ref", "crops", "WR"]`.)

Instead of an id, a workstep may also contain the crop or fertilizer itself:

```
{"date": "0000-09-23", "type": "Sowing",
 "crop": {"is_winter_crop": true,
          "species": {"include": "crops/rye.json"},
          "cultivar": {"include": "crops/rye/winter-rye.json"},
          "residue": {"include": "crop-residues/rye.json"}}}
```

### Crops

| Key                 | Description                                                                                                     |
| ------------------- | --------------------------------------------------------------------------------------------------------------- |
| `species`           | the species parameters (e.g. `crops/wheat.json`)                                                                |
| `cultivar`          | the cultivar parameters (e.g. `crops/wheat/winter-wheat.json`)                                                  |
| `residue`           | the crop residue parameters (e.g. `crop-residues/wheat.json`)                                                   |
| `is_winter_crop`    | a winter crop (N-min fertilization on `n_min_fertilizing_doy`, automatic sowing rules); default: the cultivar's |
| `is_perennial_crop` | a perennial crop; default: the cultivar's                                                                       |
| `perennial_phase`   | `{"species", "cultivar"}`: the parameters of a perennial crop after its first year                              |

Each of `species`, `cultivar` and `residue` is a parameter set: an object, an include, or an include with an `override`. A calibrated variant of a crop is a library entry with the changed values:

```
"crops": {
  "WW-cal": {
    "is_winter_crop": true,
    "species": {"include": "crops/wheat.json"},
    "cultivar": {
      "include": "crops/wheat/winter-wheat.json",
      "override": {"begin_sensitive_phase_heat_stress": [600, "°C d"]}
    },
    "residue": {"include": "crop-residues/wheat.json"}
  }
}
```

The parameters of species, cultivars, residues and fertilizers are in the [Parameter Reference](https://zalf-rpm.github.io/monica-documentation/latest/parameters/crop_parameters/overview/index.md).

______________________________________________________________________

## `rotation` and `rotations`

`rotation` is a list of cultivation methods. MONICA works through them in order and starts over at the first when it reaches the end, until the end of the simulation.

`rotations` gives several rotations, each for its own period:

```
"rotations": [
  {"start": "1991-01-01", "end": "1994-12-31", "rotation": [ ... ]},
  {"start": "1995-01-01", "end": "1997-12-31", "rotation": [ ... ]}
]
```

Note

Days outside every period of `rotations` - between two of them, or after the last one - have no management. A crop growing when its rotation's period ends stays in the field and is still harvested by its own cultivation method's worksteps; harvest it before the period ends if the next rotation starts with a sowing.

### Cultivation methods

```
{"name": "winter wheat", "worksteps": [ ... ]}
```

| Key              | Default    | Description                                                                                                      |
| ---------------- | ---------- | ---------------------------------------------------------------------------------------------------------------- |
| `worksteps`      | `[]`       | the worksteps, in order                                                                                          |
| `name`           | the crop's | a name                                                                                                           |
| `custom_id`      | `0`        | a number for your own use                                                                                        |
| `repeat`         | `true`     | `false`: used only in the first pass through the rotation                                                        |
| `can_be_skipped` | `false`    | `true`: skipped if MONICA reaches it after its planned start (e.g. because the previous crop was harvested late) |
| `is_cover_crop`  | `false`    | a cover or catch crop: used only if its crop can still be sown by its latest sowing date, else skipped           |

The worksteps of a cultivation method are processed in their order. This matters for worksteps with relative dates (below): an incorrect order can shift a date into the wrong year.

______________________________________________________________________

## When a workstep runs

A workstep runs either on a **date**, or - without a date - when its **conditions** are met (automatic worksteps) or a given time **after an event**.

### Dates

- A **relative date** has a year from `0000` to `0099`: the year offset from the year the cultivation method starts. `"0000-09-23"` is 23 September of that year, `"0001-07-27"` 27 July of the next. Cultivation methods with relative dates repeat with the rotation; their dates are recalculated in each pass.
- An **absolute date** has a year from `0100`: `"1993-05-04"`. It runs only on that day. A cultivation method with only absolute dates is used once.

A workstep dated before the start of the simulation never runs, and an unreachable date can keep MONICA from moving on to the next cultivation method.

### After an event

```
{"type": "Tillage", "after": "Harvest", "days": 2, "depth": [15, "cm"]}
{"type": "Tillage", "at": "Harvest", "depth": [15, "cm"]}
```

| Key                   | Description                                                                                                                                                        |
| --------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------ |
| `after`               | the event to wait for (case-sensitive): a workstep type (`"Sowing"`, `"Harvest"`, ...), a crop event (`"emergence"`, `"anthesis"`, `"maturity"`, `"Stage-2"`, ...) |
| `days`                | days after the event (must be at least 1)                                                                                                                          |
| `at`                  | short for `after` with `days: 1`                                                                                                                                   |
| `run_at_start_of_day` | `true` (default): the workstep is checked at the start of the day, `false`: at its end                                                                             |

Events produced later in the day (crop events, other worksteps) are usually seen by a start-of-day workstep on the next day. Set `run_at_start_of_day` when that difference matters.

Every applied workstep produces the event of its type (`Sowing`, `Harvest`, ...) and the event `Workstep`. Automatic worksteps produce both their own and the basic event: `AutomaticSowing` produces `Sowing` and `AutomaticSowing`. Output events can use these names too ([Outputs](https://zalf-rpm.github.io/monica-documentation/latest/user_guide/configuration/outputs/index.md)).

______________________________________________________________________

## The worksteps

Every workstep has a `type` and the keys `date`, `after`, `days`, `at`, `run_at_start_of_day` above. MONICA 3's names of the types (`MineralFertiliserApplication`, `OrganicFertiliserApplication`, `TillageApplication`, `IrrigationApplication`, `Seed`, `SaveMonicaState`) are still read, with a warning.

### Sowing

```
{"date": "0000-09-23", "type": "Sowing", "crop": "WR", "plant_density": 300}
```

| Key             | Unit       | Description                                         |
| --------------- | ---------- | --------------------------------------------------- |
| `crop`          |            | an id in `library.crops`, or the crop itself        |
| `plant_density` | plants m-2 | replaces the species' plant density                 |
| `initial_kcb`   |            | the initial basal crop coefficient (dual Kc method) |

### Transplant

Plants a crop that has already grown elsewhere:

```
{"date": "1991-05-20", "type": "Transplant", "crop": "SM", "plant_density": 10,
 "initial_stage": 2, "initial_temperature_sum": [150, "°C d"], "initial_lai": 0.2,
 "initial_leaf_biomass": 50, "initial_shoot_biomass": 20, "initial_root_biomass": 30,
 "post_transplant_delay": 3}
```

| Key                                                                     | Unit      | Description                                                                     |
| ----------------------------------------------------------------------- | --------- | ------------------------------------------------------------------------------- |
| `crop`, `plant_density`, `initial_kcb`                                  |           | as for `Sowing`                                                                 |
| `initial_stage`                                                         |           | the crop's development stage, counted from 0 (the output `Stage` counts from 1) |
| `initial_temperature_sum`                                               | °C d      | its temperature sum                                                             |
| `initial_lai`                                                           | m2 m-2    | its leaf area index                                                             |
| `initial_leaf_biomass`, `initial_shoot_biomass`, `initial_root_biomass` | kgDM ha-1 | its biomass                                                                     |
| `post_transplant_delay`                                                 | d         | days without growth after transplanting                                         |

### AutomaticSowing

Sows on the first day between `earliest_date` and `latest_date` on which the weather and the soil allow it, and on `latest_date` at the latest:

```
{"type": "AutomaticSowing", "crop": "WW",
 "earliest_date": "0000-09-15", "latest_date": "0000-10-20",
 "min_temperature": 12, "days_in_temperature_window": 7,
 "min_asw": 0.2, "max_asw": 0.9,
 "max_precip_3_days": 10, "max_precip_current_day": 3}
```

| Key                                              | Unit     | Default  | Condition                                                                                                                                                                     |
| ------------------------------------------------ | -------- | -------- | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `earliest_date`, `latest_date`                   | date     |          | the sowing window                                                                                                                                                             |
| `min_temperature`                                | °C       | `0`      | spring crops: today's `tmin` and the mean `tmin` of the last `days_in_temperature_window` days are at least this; winter crops: the mean `tavg` of those days is at most this |
| `days_in_temperature_window`                     | d        |          | the days of the temperature mean (at least 1)                                                                                                                                 |
| `min_asw`, `max_asw`                             | 0-1      | `0`, `1` | the available soil water of the top layer, as a share of the available water capacity, is in this range                                                                       |
| `max_precip_3_days`                              | mm       |          | the precipitation of today and the two days before is at most this                                                                                                            |
| `max_precip_current_day`                         | mm       |          | today's precipitation is at most this                                                                                                                                         |
| `temperature_sum_above_base`, `base_temperature` | °C d, °C | `0`      | the temperature sum above `base_temperature` since the start of the simulation is at least `temperature_sum_above_base`                                                       |
| `avg_soil_temperature`                           |          |          | `{"depth": [30, "cm"], "days": 5, "min_temperature": 8}`: the mean soil temperature down to `depth` over the last `days` days is at least `min_temperature`                   |
| `crop`, `plant_density`, `initial_kcb`           |          |          | as for `Sowing`                                                                                                                                                               |

`min_asw`/`max_asw` were percent in MONICA 3 (`min-%-asw`); in format 2 they are fractions.

### Harvest

```
{"date": "0001-07-27", "type": "Harvest"}
{"date": "0001-07-27", "type": "Harvest", "fruit": {"export_share": 1}, "leaf": {"export_share": [50, "%"]}}
```

| Key                                                                                                                                     | Default                | Description                                                                                                                                                   |
| --------------------------------------------------------------------------------------------------------------------------------------- | ---------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `export`                                                                                                                                | `true`                 | `true`: the primary yield (and the secondary yield, with `use_secondary_yields`) is removed, the rest is incorporated; `false`: everything stays on the field |
| `leaf`, `shoot`, `fruit`, `struct`, `sugar`                                                                                             |                        | `{"export_share": 0.85}`: the share of the organ removed; overrides `export` for that organ                                                                   |
| `crop_usage`                                                                                                                            | `"biomass-production"` | or `"green-manure"`                                                                                                                                           |
| `optimize_carbon_conservation`, `max_residue_recover_fraction`, `crop_impact_on_humus_balance`, `residue_heq`, `organic_fertilizer_heq` |                        | residue removal that keeps the humus balance (MONICA's carbon management option)                                                                              |

### AutomaticHarvest

Harvests at maturity, when the soil and the weather allow it, and on `latest_date` at the latest:

```
{"type": "AutomaticHarvest", "latest_date": "0001-09-05", "harvest_time": "maturity",
 "min_asw": 0, "max_asw": 0.99, "max_precip_3_days": 5, "max_precip_current_day": 1}
```

| Key                                           | Unit | Description                                           |
| --------------------------------------------- | ---- | ----------------------------------------------------- |
| `harvest_time`                                |      | `"maturity"` (the only option)                        |
| `latest_date`                                 | date | harvest on this day if it hasn't happened before      |
| `min_asw`, `max_asw`                          | 0-1  | the top layer's available soil water is in this range |
| `max_precip_3_days`, `max_precip_current_day` | mm   | as for `AutomaticSowing`                              |

and the keys of `Harvest`.

### Cutting

Cuts a crop (grassland, forage) and lets it grow on:

```
{"date": "1993-06-15", "type": "Cutting",
 "organs": {"leaf": [1.5, "m2 m-2", "left"], "shoot": [80, "%", "cut"]},
 "export_shares": {"leaf": 1.0, "shoot": 0.5},
 "max_assimilation_rate_after_cut": 0.8}
```

| Key                               | Description                                                                                                                                                                                                                                                                                                                                    |
| --------------------------------- | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `organs`                          | per organ (`leaf`, `shoot`, `fruit`, `struct`, `sugar`, `root`): `[value, unit, mode]` with the unit `"%"` (of the organ's biomass), `"kg ha-1"` (biomass) or `"m2 m-2"` (leaf area index, only `leaf`), and the mode `"cut"` (the amount cut, the default) or `"left"` (the amount left). Without `organs`: the cultivar's cutting components |
| `export`                          | `true` (default): the cut biomass is removed; `false`: it stays on the field                                                                                                                                                                                                                                                                   |
| `export_shares`                   | per organ, the share of the cut biomass removed (the rest stays on the field)                                                                                                                                                                                                                                                                  |
| `max_assimilation_rate_after_cut` | the share of the maximum assimilation rate the crop keeps after the cut                                                                                                                                                                                                                                                                        |

### MineralFertilization

```
{"date": "0001-04-03", "type": "MineralFertilization", "amount": [40, "kgN ha-1"], "fertilizer": "AN"}
```

| Key                | Unit      | Description                                                                                                         |
| ------------------ | --------- | ------------------------------------------------------------------------------------------------------------------- |
| `amount`           | kgN ha-1  | the nitrogen applied                                                                                                |
| `fertilizer`       |           | an id in `library.mineral_fertilizers`, or `{"id", "name", "urea", "nh4", "no3"}` (shares of the N, adding up to 1) |
| `depth` or `layer` | m / layer | where the fertilizer goes (default: the top layer)                                                                  |

### NDemandFertilization

Fertilizes up to a target amount of mineral N in the soil:

```
{"type": "NDemandFertilization", "stage": 2, "n_demand": [70, "kgN ha-1"], "depth": [30, "cm"], "fertilizer": "AN"}
```

| Key          | Unit     | Description                                                                                                                                  |
| ------------ | -------- | -------------------------------------------------------------------------------------------------------------------------------------------- |
| `n_demand`   | kgN ha-1 | the target; MONICA applies `max(0, n_demand - mineral N)`, the mineral N (NO3 + NH4) down to `depth` or the rooting depth, whichever is less |
| `depth`      | m        |                                                                                                                                              |
| `stage`      |          | without a `date`: the crop's development stage (from 1) at which to fertilize (default 1)                                                    |
| `fertilizer` |          | as for `MineralFertilization`                                                                                                                |

### OrganicFertilization

```
{"date": "1993-12-16", "type": "OrganicFertilization", "amount": [30000, "kgFM ha-1"], "fertilizer": "CADLM", "incorporate": true}
```

| Key           | Unit      | Description                                                      |
| ------------- | --------- | ---------------------------------------------------------------- |
| `amount`      | kgFM ha-1 | fresh matter applied (`[30, "t ha-1"]` works too)                |
| `fertilizer`  |           | an id in `library.organic_fertilizers`, or the fertilizer itself |
| `incorporate` |           | `true`: incorporated (less NH3 volatilization); default `false`  |
| `layer`       |           | the layer it goes to, from 1 (default 1)                         |

### Tillage

```
{"date": "0001-08-03", "type": "Tillage", "depth": [15, "cm"]}
```

| Key     | Unit | Default | Description                                     |
| ------- | ---- | ------- | ----------------------------------------------- |
| `depth` | m    | `0.3`   | mixes the soil from the surface down to `depth` |

### Irrigation

```
{"date": "1992-05-05", "type": "Irrigation", "amount": [20, "mm"],
 "parameters": {"nitrate_concentration": [10, "mg L-1"]}}
```

| Key                | Unit | Description                                                                                |
| ------------------ | ---- | ------------------------------------------------------------------------------------------ |
| `amount`           | mm   | the water applied                                                                          |
| `parameters`       |      | the water: `nitrate_concentration`, `sulfate_concentration` [mg L-1], `is_drip_irrigation` |
| `depth` or `layer` |      | where the water goes (default: the surface)                                                |

### AutomaticIrrigation

Irrigates whenever the available soil water falls below a threshold, while its cultivation method is active:

```
{"type": "AutomaticIrrigation", "irrigate_when_crop": true, "start_stage": 3, "end_stage": 5,
 "parameters": {"amount": [20, "mm"], "trigger_below_nfc": 0.5, "critical_moisture_depth": [30, "cm"]}}
```

| Key                        | Description                                                                                                                                                                                                                                                                           |
| -------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `parameters`               | the [automatic irrigation parameters](https://zalf-rpm.github.io/monica-documentation/latest/user_guide/configuration/parameters/#automatic-irrigation): `trigger_below_nfc`, `amount` or `fill_to_nfc`, `critical_moisture_depth`, `start_date`, `end_date`, `irrigation_parameters` |
| `irrigate_when_crop`       | only while a crop grows (set by `start_stage`/`end_stage`)                                                                                                                                                                                                                            |
| `start_stage`, `end_stage` | the development stages (from 1, inclusive) in which it irrigates                                                                                                                                                                                                                      |

Without `irrigate_when_crop`, give `parameters.end_date`, so the workstep ends. With `use_automatic_irrigation` in the simulation parameters, MONICA irrigates in addition, for the whole simulation.

### SetValue

Sets a model value - for example to impose a measured state:

```
{"date": "1993-07-01", "type": "SetValue", "output_id": ["soil.no3", [1, 3]], "value": [0.001, 0.002, 0.003]}
{"date": "0000-09-22", "type": "SetValue", "output_id": ["soil.no2", 1], "value": ["=", ["soil.no2", 2], "*", 0.5]}
```

| Key         | Description                                                                                                                                                                                                                                                                                                                                                                                                                                                                                               |
| ----------- | --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `output_id` | the value to set, as an output column: an [output name](https://zalf-rpm.github.io/monica-documentation/latest/user_guide/configuration/outputs/#output-names) (layers from 1, ranges inclusive) or `{"path": ...}`. Every output that is a model value can be set (`soil.moisture`, `soil.no3`, `soil.nh4`, `soil.no2`, `soil.urea`, `crop.lai`, `crop.stage`, any path; MONICA 3's `Mois`, `NO3`, ... with `monica:monica3`); calculated outputs (`crop.yield`, `soil.soc`, ...) and depth ranges can't |
| `value`     | a number (for every selected layer), a list (one per layer), another output name (its value), or `["=", a, op, b]` with `+ - * /` and numbers or output names                                                                                                                                                                                                                                                                                                                                             |

### SaveState

Saves the [model state](https://zalf-rpm.github.io/monica-documentation/latest/parameters/general_parameters/simulation_parameters/#saving-and-loading-the-model-state) at the end of the day it runs on, e.g. every spring of a repeating rotation:

```
{"date": "0001-04-15", "type": "SaveState", "path": "states/state-{date}.json"}
```

| Key                                           | Unit | Default          | Description                                                      |
| --------------------------------------------- | ---- | ---------------- | ---------------------------------------------------------------- |
| `path`                                        |      |                  | the file; `{date}` is replaced by the day; ending in `.gz`: gzip |
| `no_of_previous_days_serialized_climate_data` | d    | the simulation's | the climate days kept in the state                               |

Always at the end of the day, after the other worksteps and the outputs, so that a run can continue the state exactly. Snapshots on calendar days or at events, independent of the rotation, are simpler with `save.at` in the simulation parameters. MONICA 3's `SaveMonicaState` is read as `SaveState`.

______________________________________________________________________

## A complete example

The release packages contain `projects/Hohenfinow2-format2-features/split.jsonc`: two rotations with their own periods, automatic sowing and harvest of winter wheat until 1994, then winter rye with relative dates; the site and the library come from files of their own.
