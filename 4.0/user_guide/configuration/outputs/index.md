# Outputs

The `output` section says **what** MONICA writes (the columns), **when** (the events), and **where** (the files).

```
"output": {
  "file": "sim-out.csv",
  "events": [
    {"event": "daily", "columns": ["date", "crop.stage", "crop.lai", ["soil.moisture", [1, 3]], "weather.precipitation"]},
    {"event": "yearly", "columns": ["date.year", ["water.recharge", "SUM"], ["nitrogen.leaching", "SUM"]]},
    {"event": "crop", "file": "crops.csv",
     "columns": ["crop.name", ["date|sowing", "FIRST"], ["date|harvest", "LAST"], ["crop.yield", "LAST"]]}
  ]
}
```

The columns are [output names](#output-names): readable names such as `crop.lai` are built in; MONICA 3's names (`LAI`, `Mois`, ...) and the ICASA codes of AgMIP (`LAID`, `CWAD`, ...) are sets a document switches on.

______________________________________________________________________

## Files

| Key               | Default                   | Description                                                                                                                              |
| ----------------- | ------------------------- | ---------------------------------------------------------------------------------------------------------------------------------------- |
| `file`            | none                      | the output file, relative to the document. Without a file the results go to the screen (stdout)                                          |
| `write_file`      | `true` if a file is given | `false`: nothing is written to a file                                                                                                    |
| `file_per_event`  | `false`                   | `true`: every event without a `file` of its own goes to a file named after `file` and the event: `sim-out_daily.csv`, `sim-out_crop.csv` |
| `csv`             |                           | the CSV options below                                                                                                                    |
| `events`          |                           | the list of events and their columns                                                                                                     |
| `rows_as_objects` | `false`                   | for server replies: each row as a JSON object keyed by the column names, instead of one list per column                                  |

An event with its own `"file"` (relative to the document) is written there, with only its rows. The events without one go to `file`, one section after the other, each headed by the event's name:

```
"yearly"
date.year,water.recharge,nitrogen.leaching
[],[mm],[kgN ha-1]
1991,74.6,3.1
...
```

(MONICA 3: `path-to-output` + `file-name` were relative to the working directory; format 2's `file` is relative to the document. MONICA 3's `monica-run -m` is `"file_per_event": true`.)

### CSV options (`csv`)

| Key                        | Default | Description                                                                    |
| -------------------------- | ------- | ------------------------------------------------------------------------------ |
| `separator`                | `","`   | the column separator                                                           |
| `include_header_row`       | `true`  | a row with the column names                                                    |
| `include_units_row`        | `true`  | a row with the units, e.g. `[kgDM ha-1]`                                       |
| `include_aggregation_rows` | `false` | two rows with the columns' definitions, as MONICA understood them and as given |
| `precision`                | `6`     | significant digits of the numbers                                              |

The defaults differ from MONICA 3's (which had no rows and no separator unless they were set); the converter writes the old settings into the document.

______________________________________________________________________

## Events: when a row is written

Each entry of `events` is `{"event": ..., "columns": [...]}` (or a [shortcut](#shortcuts-whole-events-by-name)) and produces one section (or file). The event is one of

| Event                             | Meaning                                                                                                                                                                                                                                                                                   |
| --------------------------------- | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `"daily"`                         | a row every day                                                                                                                                                                                                                                                                           |
| `"monthly"`                       | a row per month, aggregated over the month                                                                                                                                                                                                                                                |
| `"yearly"`                        | a row per year, aggregated over the year                                                                                                                                                                                                                                                  |
| `"run"`                           | one row, aggregated over the whole simulation                                                                                                                                                                                                                                             |
| `"crop"`                          | a row per crop, aggregated from sowing to harvest                                                                                                                                                                                                                                         |
| `"xxxx-03-31"`                    | a row on every date that matches; `xxxx` is any year, `xx` any month or day; a day beyond the month's end is its last day (`xxxx-xx-31`)                                                                                                                                                  |
| a workstep or crop event          | a row when it happens: `"Sowing"`, `"Harvest"`, `"Cutting"`, `"MineralFertilization"`, `"OrganicFertilization"`, `"Tillage"`, `"Irrigation"`, `"AutomaticIrrigation"`, `"SetValue"`, `"emergence"`, `"anthesis"`, `"maturity"`, `"cereal-stem-elongation"`, `"Stage-1"`, `"Stage-2"`, ... |
| `["at", "crop.stage", "=", 2]`    | a row each day the condition holds; short: `["crop.stage", "=", 2]`, also with layers: `[["soil.moisture", 1], "<", 0.15]`                                                                                                                                                                |
| `["while", "crop.stage", "=", 5]` | aggregated over the days the condition holds                                                                                                                                                                                                                                              |
| an object                         | `start`/`end` (the event is active between these dates), `from`/`to` (aggregate from one event or date to another), `at`, `while`                                                                                                                                                         |

Examples of the object form:

| Event                                                                         | Meaning                                                             |
| ----------------------------------------------------------------------------- | ------------------------------------------------------------------- |
| `{"from": "Sowing", "to": "anthesis"}`                                        | aggregated from sowing to anthesis                                  |
| `{"start": "xxxx-05-01", "end": "xxxx-07-31", "at": "xxxx-xx-15"}`            | on the 15th of May, June and July                                   |
| `{"from": "Sowing", "to": "anthesis", "while": ["water.et_ratio", "<", 0.4]}` | aggregated from sowing to anthesis, on the days with drought stress |

The shortcuts are: `"daily"` = `{"at": "xxxx-xx-xx"}`, `"monthly"` = `{"from": "xxxx-xx-01", "to": "xxxx-xx-31"}`, `"yearly"` = `{"from": "xxxx-01-01", "to": "xxxx-12-31"}`, `"crop"` = `{"from": "Sowing", "to": "Harvest"}`, `"run"` = from the first to the last day.

Tip

With `file_per_event`, an event named by a word gets a file named after it (`sim-out_crop.csv`); one in the object or list form is numbered by its place in `events` (`sim-out_event-3.csv`) - give it a `"name"` (`{"event": {"from": "Sowing", "to": "anthesis"}, "name": "vegetative", ...}` → `sim-out_vegetative.csv`, and the section is called so) or a `"file"` of its own.

### Shortcuts: whole events by name

A shortcut is a complete entry of `events` - the event and its columns - by name. A water balance, say, needs the right columns *and* the right event; a shortcut brings both:

```
"events": [
  "monica:water-balance",                                                   // one row per year
  {"include": "monica:water-balance", "event": "daily", "name": "wb-daily"}, // the same columns, daily
  {"include": "events/my-n-check.jsonc"},                                   // one of your own
  "monica:crop-summary"
]
```

- `"monica:<name>"` is short for `{"include": "monica:<name>"}`. Next to the include, `event`, `file` and `name` replace the shortcut's own. To change the columns, write the event out yourself.
- The section - and with `file_per_event` the file, `sim-out_water-balance.csv`
- is named after the shortcut (or after the included file: `my-n-check`). Two entries with the same name are an error: give one a `"name"`.
- **Your own shortcuts** are files holding one event, `{"event": ..., "columns": [...]}`, included relative to the document. So a project shares its standard tables the way it shares [output names](#output-names).
- `monica-run resolve` writes each shortcut out as the event it runs, with its columns.

The built-in shortcuts and the columns each one writes: [format 2 reference, "Output shortcuts"](https://zalf-rpm.github.io/monica-documentation/latest/parameters/format2_reference/#output-shortcuts-outputevents) (generated from the same file MONICA reads).

| Shortcut               | Event    | What                                                                                                             |
| ---------------------- | -------- | ---------------------------------------------------------------------------------------------------------------- |
| `monica:weather`       | `daily`  | the day's weather                                                                                                |
| `monica:crop-daily`    | `daily`  | the crop's state: stage, LAI, biomass, yield, rooting depth, N, the water and N stress                           |
| `monica:crop-summary`  | `crop`   | one row per crop: sowing, harvest, yield, maximum biomass and LAI, N uptake, transpiration and ET, mean stresses |
| `monica:water-balance` | `yearly` | the soil's water balance, see below                                                                              |

#### The water balance: `monica:water-balance`

Its columns are exactly the terms of MONICA's own daily check of the soil's water balance, so the rows of the table close:

```
water.storage (this row) - water.storage (the row before)
  =   water.irrigation + water.surface_input + water.capillary_rise_added
    + water.minimum_moisture_added + water.groundwater_inflow
    - water.runoff - water.evaporation - water.evaporation_surface
    - water.transpiration_soil - water.shared_transpiration - water.drainage
```

with every flux summed over the row's days, all in mm:

| Column                                           |                                                                                                                     |
| ------------------------------------------------ | ------------------------------------------------------------------------------------------------------------------- |
| `water.storage`                                  | the water in the profile and on its surface, at the row's end (`LAST`)                                              |
| `water.irrigation`                               | irrigation (it goes onto the surface, or into a layer, before the day's soil water step)                            |
| `water.surface_input`                            | water reaching the soil surface: rain after interception, minus what the snow keeps, plus its melt water            |
| `water.capillary_rise_added`                     | water capillary rise brings into the profile                                                                        |
| `water.minimum_moisture_added`                   | water MONICA adds to keep the minimum moisture after evapotranspiration                                             |
| `water.groundwater_inflow`                       | with a groundwater table: the groundwater's net exchange with the profile (negative: it takes)                      |
| `water.runoff`                                   | surface runoff                                                                                                      |
| `water.evaporation`, `water.evaporation_surface` | evaporation from the soil and from the surface water                                                                |
| `water.transpiration_soil`                       | transpiration taken from the soil                                                                                   |
| `water.shared_transpiration`                     | intercropping with shared water use: the other crop's transpiration from this soil                                  |
| `water.drainage`                                 | water leaving the profile at its bottom (0 with a groundwater table: then it is part of `water.groundwater_inflow`) |

The first row has no row before it. MONICA's tests check that every row closes, daily and yearly, on all test simulations, with a groundwater table and with intercropping. It doesn't hold with an evapotranspiration [module](https://zalf-rpm.github.io/monica-documentation/latest/user_guide/configuration/modules/index.md) (its terms aren't MONICA's), and with intercropping only in the first crop's output (the second crop's run works on a copy of the soil).

There is no nitrogen balance shortcut yet: the soil's N balance has terms between MONICA's components (fertilizers, residues, harvest, incorporation) that its check doesn't cover yet.

______________________________________________________________________

## Columns: what is written

A column is an **output name** - such as `"crop.yield"` or `"soil.moisture"` - with optional layers or an organ, an aggregation, and a display name:

| Column                                     | Meaning                                                                                  |
| ------------------------------------------ | ---------------------------------------------------------------------------------------- |
| `"crop.lai"`                               | the value                                                                                |
| `["weather.precipitation", "SUM"]`         | aggregated over the event's period                                                       |
| `["soil.moisture", 1]`                     | layer 1 (layers count from 1)                                                            |
| `["soil.moisture", [1, 3]]`                | layers 1 to 3, one column each (`soil.moisture_1`, `soil.moisture_2`, `soil.moisture_3`) |
| `["soil.moisture", [1, 3, "AVG"]]`         | one value from layers 1 to 3                                                             |
| `["soil.moisture", {"depth": [0, 0.3]}]`   | one value from the soil from 0 to 0.3 m, whatever the layers                             |
| `["soil.moisture", [1, 9, "AVG"], "LAST"]` | layers 1 to 9 averaged each day, the last day of the period                              |
| `["crop.organ_biomass", "Leaf"]`           | an organ: `Root`, `Leaf`, `Shoot`, `Fruit`, `Struct`, `Sugar`                            |
| `["crop.organ_biomass", "Leaf", "MAX"]`    | an organ, aggregated                                                                     |
| `"date\|sowing"`                           | a display name: the column is called `sowing`                                            |

Output names are case-sensitive; operations and organs aren't.

### Aggregation over time

For an event with a period (`monthly`, `yearly`, `crop`, `run`, `from`/`to`, `while`), each column is aggregated over the period:

| Operation              |                                                                                                                |
| ---------------------- | -------------------------------------------------------------------------------------------------------------- |
| `AVG`                  | the mean (the default for numbers)                                                                             |
| `SUM`                  | the sum - for fluxes such as `weather.precipitation`, `water.et_actual`, `water.recharge`, `nitrogen.leaching` |
| `MIN`, `MAX`, `MEDIAN` |                                                                                                                |
| `FIRST`, `LAST`        | the value on the first or the last day (use them for texts: `["date", "LAST"]`, `["crop.name", "FIRST"]`)      |

For an event without a period (`daily`, a date, a workstep event) the operation has no effect.

### Layers and depth ranges

A value per soil layer (`soil.moisture`, `soil.no3`, `soil.temperature`, `soil.soc`, ...) needs layers or a depth range - without them it is written as 0, and MONICA warns about it. A **layer range** `[from, to, op]` gives one column per layer, or with `op` one value:

| `op`                                    | one value from the layers                                                                                                                                 |
| --------------------------------------- | --------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `AVG`                                   | the mean                                                                                                                                                  |
| `SUM`                                   | the sum - for amounts per layer, e.g. `soil.mineral_n_mass` [kgN ha-1]                                                                                    |
| `INT`                                   | the integral: value × layer thickness, summed - for values per volume, e.g. `soil.no3` [kgN m-3] gives kgN m-2, `soil.moisture` [m3 m-3] gives m of water |
| `MIN`, `MAX`, `MEDIAN`, `FIRST`, `LAST` |                                                                                                                                                           |

A **depth range** `{"depth": [from, to, op]}` (depths in m, or `[30, "cm"]`) takes the parts of the layers between the two depths, whatever the layer thickness - so the same output works with 10 cm and 5 cm layers. `op` is `AVG` (by thickness, the default), `INT`, `SUM` (each layer adds its share), `MIN`, `MAX`, `MEDIAN`, `FIRST` or `LAST`.

```
["soil.moisture", {"depth": [0, 0.3]}],                            // mean moisture 0-30 cm [m3 m-3]
["soil.moisture|water_0_90cm", {"depth": [0, [90, "cm"], "INT"]}], // water 0-90 cm [m]
["soil.no3|no3_0_30cm", {"depth": [0, 0.3, "INT"]}],               // nitrate-N 0-30 cm [kgN m-2]
["nitrogen.mineralization_layer", {"depth": [0, 0.9, "SUM"]}]      // mineralization 0-90 cm [kgN ha-1]
```

MONICA warns about a `SUM` over a depth of a value per volume (it grows with thinner layers) and about an `INT` of a value that isn't per volume. `crop.rooted_layers` is the rooting depth in layers, `crop.rooting_depth` in m.

### Any model value by its path

Besides the output names, a column can name any value of the model by its **path** - the same names as in the parameters:

```
"soil_moisture.actual_evapotranspiration",
["soil_column.layers.moisture", [1, 3]],
{"path": "current_crop_module.leaf_area_index", "name": "LAI"}
```

The object form has these keys:

| Key       |                                                                                   |
| --------- | --------------------------------------------------------------------------------- |
| `path`    | the model value, or an [output name](#output-names)                               |
| `name`    | the column name (default: the path)                                               |
| `unit`    | the unit shown (default: the value's own)                                         |
| `layers`  | as above: `1`, `[1, 3]`, `[1, 3, "AVG"]`, `{"depth": [0, 0.3]}`                   |
| `organ`   | for a value per organ: `root`, `leaf`, `shoot`, `fruit`, `struct`, `sugar`        |
| `agg`     | the aggregation over time                                                         |
| `round`   | decimal places (also of a value aggregated over layers or a depth range)          |
| `calc`    | a calculation, see below                                                          |
| `missing` | what a value that isn't there is written as, see [below](#missing-values-missing) |

The paths start with the parts of the model: `soil_column` (and its `layers`), `soil_moisture`, `soil_organic`, `soil_transport`, `current_crop_module`, `climate_data.#last` (today's weather), and `modules.<process>_drivers.<name>` for [modules](https://zalf-rpm.github.io/monica-documentation/latest/user_guide/configuration/modules/index.md).

An organ can be named in the path too: `current_crop_module.organ_biomass.leaf`.

### Derived values: `derived.*`

Some values aren't stored in the model but computed from it: the date's parts, the crop's name, the yields, the soil's organic carbon per layer, the pools of the organic layers. They have paths of their own under `derived.` and are used like any other path:

```
"derived.crop.primary_yield",
["derived.soil.organic_carbon", {"depth": [0, 0.3]}],
{"path": "derived.crop.organ_biomass", "organ": "leaf", "round": 1},
{"path": "derived.date.day_of_year", "cast": "INT"}
```

The complete list, with units, is at the end of the [format 2 reference](https://zalf-rpm.github.io/monica-documentation/latest/parameters/format2_reference/#derived-values-output-paths). They aren't rounded (neither are the readable names: `crop.yield` is `{"path": "derived.crop.primary_yield"}`); MONICA 3's names round them as before (`Yield` is `{"path": "derived.crop.primary_yield", "round": 1}`).

### Calculations: `calc`

A column in the object form can calculate with other values:

```
{"path": "soil_moisture.actual_evapotranspiration", "name": "ETa/ET0", "unit": "1",
 "calc": [["/", "soil_moisture.reference_evapotranspiration"]], "agg": "AVG"},
{"path": "climate_data.#last.tmax", "name": "hot_days", "unit": "d",
 "calc": [">=", 30], "agg": "SUM"}
```

`calc` is a list of steps applied left to right, without precedence; a single step may be written without the outer list. A step is `[operator, operand]` or `[function]`, with the operators and functions of the [climate columns](https://zalf-rpm.github.io/monica-documentation/latest/user_guide/configuration/run_and_climate/#calculations-calc) (comparisons give 1 or 0). An operand is a number or another output in any column form - also an object with its own `calc`, which is how to write brackets. The steps are applied each day; the aggregation over time (`agg`) then works on the results. Values per layer are combined layer by layer.

The arithmetic follows IEEE: a division by zero gives `inf`, `0/0` gives `NaN`, and the CSV shows them.

**The conditional step** `["?", then, else]`: where the value so far isn't 0 (a comparison gives 1 or 0), `then`, otherwise `else` - each a number or an output. A ratio without a division by zero:

```
{"path": "water.et_potential", "name": "eta_etc", "round": 2,
 "calc": [[">", 0], ["?", {"path": "water.et_actual", "calc": ["/", "water.et_potential"]}, 1]]}
```

### Missing values: `missing`

A value that isn't there - no crop yet, a layer below the soil profile, an organ the species doesn't have - is written as `missing` says:

| `missing`                      | written                                           | in a layer aggregate (`AVG`, `SUM`, ...)              |
| ------------------------------ | ------------------------------------------------- | ----------------------------------------------------- |
| `0` (the default, as MONICA 3) | 0                                                 | counts as 0                                           |
| a number, e.g. `-9999`         | that number                                       | left out                                              |
| `"NaN"`                        | `NaN`                                             | left out                                              |
| `null`                         | an empty cell (`null` in JSON)                    | left out; the aggregation over time leaves it out too |
| `"last"`                       | for a layer: the value of the last layer there is | left out                                              |

```
{"path": "crop.lai", "missing": null, "agg": "AVG"}   // the average LAI of the days with a crop
```

In a `calc` a missing value stays missing (also through the branch a `"?"` takes, not through the other one), and the result is written as `missing` says - `crop.lai + 1` without a crop is not 1.

### Output names

An output name such as `crop.lai` or `soil.moisture` is a **definition** of a column: a path plus perhaps a unit, layers, a `calc`, rounding. Where the names come from:

| Set                | Names                                                                                                                                                                                               | On                                                                     |
| ------------------ | --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ---------------------------------------------------------------------- |
| the readable names | `crop.lai`, `crop.yield`, `water.et_actual`, `soil.moisture`, ... ([the list](#common-output-names))                                                                                                | always                                                                 |
| `monica:monica3`   | MONICA 3's names: `LAI`, `Yield`, `Act_ET`, `Mois`, ...                                                                                                                                             | with `{"include": "monica:monica3"}`; a converted MONICA 3 file has it |
| `monica:icasa`     | the ICASA codes of AgMIP and AMEI: `LAID`, `CWAD`, `CWAM`, `ETCM`, ... ([ICASA codes](https://zalf-rpm.github.io/monica-documentation/latest/user_guide/configuration/output_names_icasa/index.md)) | with `{"include": "monica:icasa"}`                                     |
| your own           | anything                                                                                                                                                                                            | in `library.outputs`, or a file of them included there                 |

All of them go into `library.outputs`: definitions (name → definition), a file of definitions, a built-in set, or a list of these - a later definition of a name replaces an earlier one:

```
"library": {
  "outputs": [
    {"include": "monica:monica3"},            // Mois, Yield, ... as in MONICA 3
    {"include": "../common/my-outputs.jsonc"}, // a file of your own: name -> definition
    {
      "yield_t":    {"path": "crop.yield", "calc": ["/", 1000], "unit": "t ha-1", "round": 2},
      "water_0_30": {"path": "soil.moisture", "layers": {"depth": [0, 0.3, "INT"]}, "round": 4,
                     "description": "water storage 0-30 cm [m]"},
      "eta_et0":    {"path": "water.et_actual", "calc": ["/", "water.et0"], "unit": "1", "round": 3},
      "Mois":       {"path": "Mois", "round": 2}   // MONICA 3's Mois, rounded to 2 digits
    }
  ]
}
```

A definition is a column object (the keys above, and `description`). The names are then used like any other:

```
{"event": "crop", "columns": ["crop.name", ["yield_t", "LAST"], ["water_0_30", "AVG"]]},
{"event": "daily", "columns": ["date", "eta_et0", ["Mois", [1, 3]]]}
```

(`eta_et0` is daily here: on a day with `water.et0` = 0 the ratio is `NaN` or `inf`, and an average over the crop's days would be too.)

- **`path`** is a path into the model or another output's name. A name brings its definition along (rounding, unit, layers, `calc`), which the definition's other keys then change.
- **Where a name is looked up:** in the document's definitions (with the included files and `monica:icasa`), then in MONICA 3's names (if included), then in the readable names, then as a path. A definition may use its own name for the built-in one (`"Mois"` above). One that comes back to itself (`A` → `B` → `A`) is left out with a message.
- **With a `calc`** the value and its operands are read unrounded and only the result is rounded, as `round` says; the column has no unit unless `unit` gives one. A name's own `calc` comes first, then the steps of the column that uses it.
- **Everywhere an output name goes:** in the array form (`["yield_t", "MAX"]`, `["water_0_30", "AVG"]`), as an operand of a `calc`, as a column object's `path`, in an event's condition, in a [`SetValue`](https://zalf-rpm.github.io/monica-documentation/latest/user_guide/configuration/rotations_and_worksteps/index.md) workstep. A display name works as with any name: `"yield_t|yield"`.
- **Your own sets:** a file of definitions (name → definition, comments allowed) is included with `{"include": "file.jsonc"}`, relative to the document - so a project, a group or an exercise shares one list of output names, and each document switches it on where it wants it.

A definition is checked when the document is read (it needs a `path`, only the keys above); whether its path and `calc` work is checked when a column uses it.

#### The readable names

They are defined in [`outputs-named.jsonc`](https://github.com/zalf-rpm/monica/blob/main/src/monica/io/outputs-named.jsonc), which is built into MONICA: `domain.quantity`, with the domains `date`, `weather`, `crop`, `water`, `soil`, `nitrogen`, `carbon` and `management`. Each has the value of a MONICA 3 name (its description names it), without rounding and with the unit of the model's value. MONICA 3's duplicates are gone, and some values have a name for the first time (`water.drainage`, `water.transpiration_potential`, `soil.mineral_n_mass`, `soil.water_storage`, `crop.harvest_index`, ...).

The stresses are turned around

`crop.water_stress`, `crop.n_stress`, `crop.heat_stress`, `crop.frost_stress`, `crop.oxygen_stress` are **0 = no stress, 1 = the process stops** (as DSSAT and AgMIP report stresses): 1 minus MONICA 3's factors `TraDef`, `NDef`, `HeatRed`, `FrostRed`, `OxRed` (1 = no stress). Without a crop they are 0.

#### MONICA 3's names: `monica:monica3`

MONICA 3's 182 output names (`AbBiom`, `Act_ET`, `Mois`, `TraDef`, ...) are defined in [`outputs.jsonc`](https://github.com/zalf-rpm/monica/blob/main/src/monica/io/outputs.jsonc): a path plus rounding, e.g. `"Act_ET": {"path": "soil_moisture.actual_evapotranspiration", "round": 1, "unit": "mm"}`, a [derived value](#derived-values-derived) (`"Yield": {"path": "derived.crop.primary_yield", "round": 1}`) or a `calc` (`Pot_ET`, `ETa/ETc`). They give exactly MONICA 3's values.

A format 2 document has them only with

```
"library": {"outputs": {"include": "monica:monica3"}}
```

Without it, a MONICA 3 name is left out with a message that gives the readable name: `ignoring output "Mois" - a MONICA 3 name: use "soil.moisture", or include MONICA 3's names: ...`. A MONICA 3 file (sim.json + crop.json + site.json, also a request to a server in the old format) is converted with the include, so it runs as it did; [`monica-run convert`](https://zalf-rpm.github.io/monica-documentation/latest/user_guide/configuration/converting_from_monica_3/index.md) writes it into the new document.

Unlike your own definitions, MONICA 3's names don't round a value aggregated over layers or a depth range (as in MONICA 3). The organic outputs (`SOMf`, `Nmin`, `OrgN`, ...) have `"missing": "last"`: below the organic layers they repeat the last organic layer's value, as MONICA 3 did - except that a layer range past them now has as many values as columns (MONICA 3 wrote fewer, and the row's later columns shifted).

#### The ICASA codes: `monica:icasa`

For AgMIP and AMEI exercises, `{"include": "monica:icasa"}` makes the ICASA codes output names. Some of them only make sense in a particular event (`CWAA` at anthesis, `CWAM` at maturity, `ETCM` summed over the season): see [ICASA output codes](https://zalf-rpm.github.io/monica-documentation/latest/user_guide/configuration/output_names_icasa/index.md).

Note

An unknown output name or path is left out with a message, e.g. `parse_output_ids: ignoring output "Tavgg" - no field "Tavgg" on Monica_Model`. (MONICA 3 left it out silently.)

______________________________________________________________________

## Common output names

The complete list, with every name's path and description, is MONICA's [`outputs-named.jsonc`](https://github.com/zalf-rpm/monica/blob/main/src/monica/io/outputs-named.jsonc); the [format 2 reference](https://zalf-rpm.github.io/monica-documentation/latest/parameters/format2_reference/index.md) gives the units of the paths. MONICA 3's names (with `monica:monica3`) are in [`outputs.jsonc`](https://github.com/zalf-rpm/monica/blob/main/src/monica/io/outputs.jsonc); the MONICA 3 documentation describes them by topic.

| Name                                                                                                                                                                     | Unit                             |                                                                  | MONICA 3                                                                         |
| ------------------------------------------------------------------------------------------------------------------------------------------------------------------------ | -------------------------------- | ---------------------------------------------------------------- | -------------------------------------------------------------------------------- |
| `date`, `date.year`, `date.month`, `date.day_of_year`                                                                                                                    |                                  | the date                                                         | `Date`, `Year`, `Month`, `DOY`                                                   |
| `crop.name`                                                                                                                                                              |                                  | the crop's name                                                  | `Crop`                                                                           |
| `management.cultivation_method`                                                                                                                                          |                                  | the number of the cultivation method                             | `CM-count`                                                                       |
| `crop.stage`                                                                                                                                                             |                                  | the development stage (from 1)                                   | `Stage`                                                                          |
| `crop.temperature_sum`                                                                                                                                                   | °C d                             | temperature sum                                                  | `TempSum`                                                                        |
| `crop.aboveground_biomass`                                                                                                                                               | kgDM ha-1                        | aboveground biomass                                              | `AbBiom`                                                                         |
| `crop.organ_biomass` (organ)                                                                                                                                             | kgDM ha-1                        | biomass of an organ                                              | `OrgBiom`                                                                        |
| `crop.yield`, `crop.secondary_yield`                                                                                                                                     | kgDM ha-1                        | primary and secondary yield                                      | `Yield`, `SecondaryYield`                                                        |
| `crop.lai`                                                                                                                                                               | m2 m-2                           | leaf area index                                                  | `LAI`                                                                            |
| `crop.height`                                                                                                                                                            | m                                | crop height                                                      | `Height`                                                                         |
| `crop.rooting_depth`, `crop.effective_rooting_depth`                                                                                                                     | m                                | rooting depth, effective rooting depth                           | `RootingDepth`, `EffRootDep`                                                     |
| `crop.n_aboveground`, `crop.n_yield`                                                                                                                                     | kgN ha-1                         | N in the aboveground biomass, in the yield                       | `AbBiomN`, `YieldN`                                                              |
| `crop.protein`                                                                                                                                                           | kg kg-1                          | raw protein concentration                                        | `Protein`                                                                        |
| `crop.n_uptake`, `crop.n_uptake_sum`                                                                                                                                     | kgN ha-1                         | N uptake, cumulated                                              | `ActNup`, `SumNUp`                                                               |
| `crop.n_fixed`                                                                                                                                                           | kgN ha-1                         | biologically fixed N                                             | `NFixed`                                                                         |
| `water.transpiration`, `crop.water_stress`                                                                                                                               | mm, 0-1                          | transpiration, water stress (0 = none)                           | `Tra`, `TraDef`                                                                  |
| `water.et_ratio`                                                                                                                                                         |                                  | actual / potential evapotranspiration                            | `ETa/ETc`                                                                        |
| `crop.n_stress`, `crop.heat_stress`, `crop.frost_stress`, `crop.oxygen_stress`                                                                                           | 0-1                              | stresses: N, heat, frost, oxygen (0 = none)                      | `NDef`, `HeatRed`, `FrostRed`, `OxRed`                                           |
| `carbon.gpp`, `carbon.npp`, `carbon.autotrophic_respiration`                                                                                                             | kgC ha-1                         | gross and net primary production, autotrophic respiration        | `GPP`, `NPP`, `Ra`                                                               |
| `soil.moisture` (layers)                                                                                                                                                 | m3 m-3                           | soil moisture                                                    | `Mois`                                                                           |
| `soil.available_water` (layers)                                                                                                                                          | m3 m-3                           | plant-available soil water                                       | `PASW`                                                                           |
| `soil.temperature` (layers), `soil.surface_temperature`                                                                                                                  | °C                               | soil and surface temperature                                     | `STemp`, `SurfTemp`                                                              |
| `soil.no3`, `soil.nh4`, `soil.no2`, `soil.urea` (layers)                                                                                                                 | kgN m-3                          | nitrate, ammonium, nitrite, urea                                 | `NO3`, `NH4`, `NO2`, `Carb`                                                      |
| `soil.mineral_n` (layers)                                                                                                                                                | kgN m-3                          | mineral N                                                        | `N`                                                                              |
| `nitrogen.mineralization_layer` (layers)                                                                                                                                 | kgN ha-1                         | net N mineralization                                             | `Nmin`                                                                           |
| `soil.soc` (layers)                                                                                                                                                      | kgC kg-1                         | soil organic carbon                                              | `SOC`                                                                            |
| `soil.soc_stock` (layers)                                                                                                                                                | gC m-2                           | soil organic carbon                                              | `SOC-X-Y`                                                                        |
| `weather.precipitation`, `water.irrigation`                                                                                                                              | mm                               | precipitation, irrigation                                        | `Precip`, `Irrig`                                                                |
| `water.et0`, `water.et_actual`, `water.evaporation`                                                                                                                      | mm                               | reference and actual evapotranspiration, actual evaporation      | `ET0`, `Act_ET`, `Act_Ev`                                                        |
| `water.infiltration`, `water.runoff`, `water.recharge`                                                                                                                   | mm                               | infiltration, surface runoff, groundwater recharge               | `Infilt`, `RunOff`, `Recharge`                                                   |
| `water.percolation`, `water.capillary_rise` (layers)                                                                                                                     | mm                               |                                                                  | `PercolationRate`, `CapillaryRise`                                               |
| `water.snow_depth`, `water.frost_depth`                                                                                                                                  | mm, m                            | snow depth, frost depth                                          | `SnowD`, `FrostD`                                                                |
| `water.groundwater_depth`                                                                                                                                                | m                                | groundwater depth                                                | `Groundw`                                                                        |
| `nitrogen.leaching`                                                                                                                                                      | kgN ha-1                         | N leaching                                                       | `NLeach`                                                                         |
| `nitrogen.fertilizer_mineral`                                                                                                                                            | kgN ha-1                         | mineral N fertilization                                          | `NFert`                                                                          |
| `nitrogen.n2o`, `nitrogen.volatilization`, `nitrogen.denitrification`                                                                                                    | kgN ha-1                         | N2O, NH3 volatilization, denitrification                         | `N2O`, `NH3`, `Denit`                                                            |
| `carbon.nep`, `carbon.nee`, `carbon.heterotrophic_respiration`                                                                                                           | kgC ha-1                         | net ecosystem production and exchange, heterotrophic respiration | `NEP`, `NEE`, `Rh`                                                               |
| `weather.tmin`, `weather.tavg`, `weather.tmax` / `weather.precipitation` / `weather.radiation` / `weather.wind` / `weather.relative_humidity` / `weather.sunshine_hours` | °C / mm / MJ m-2 / m s-1 / % / h | today's weather                                                  | `Tmin`, `Tavg`, `Tmax` / `Precip` / `Globrad` / `Wind` / `Relhumid` / `Sunhours` |
| `weather.co2`                                                                                                                                                            | ppm                              | atmospheric CO2                                                  | `AtmCO2`                                                                         |
