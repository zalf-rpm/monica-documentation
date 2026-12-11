# Outputs

The `output` section says **what** MONICA writes (the columns), **when** (the
events), and **where** (the files).

```jsonc
"output": {
  "file": "sim-out.csv",
  "events": [
    {"event": "daily", "columns": ["Date", "Stage", "LAI", ["Mois", [1, 3]], "Precip"]},
    {"event": "yearly", "columns": ["Year", ["Recharge", "SUM"], ["NLeach", "SUM"]]},
    {"event": "crop", "file": "crops.csv",
     "columns": ["Crop", ["Date|sowing", "FIRST"], ["Date|harvest", "LAST"], ["Yield", "LAST"]]}
  ]
}
```

---

## Files

| Key | Default | Description |
|---|---|---|
| `file` | none | the output file, relative to the document. Without a file the results go to the screen (stdout) |
| `write_file` | `true` if a file is given | `false`: nothing is written to a file |
| `file_per_event` | `false` | `true`: every event without a `file` of its own goes to a file named after `file` and the event: `sim-out_daily.csv`, `sim-out_crop.csv` |
| `csv` | | the CSV options below |
| `events` | | the list of events and their columns |
| `rows_as_objects` | `false` | for server replies: each row as a JSON object keyed by the column names, instead of one list per column |

An event with its own `"file"` (relative to the document) is written there,
with only its rows. The events without one go to `file`, one section after
the other, each headed by the event's name:

```text
"yearly"
Year,Recharge,NLeach
[],[mm],[kgN ha-1]
1991,74.6,3.1
...
```

(MONICA 3: `path-to-output` + `file-name` were relative to the working
directory; format 2's `file` is relative to the document. `monica-run -m`
still works and means `file_per_event`.)

### CSV options (`csv`)

| Key | Default | Description |
|---|---|---|
| `separator` | `","` | the column separator |
| `include_header_row` | `true` | a row with the column names |
| `include_units_row` | `true` | a row with the units, e.g. `[kgDM ha-1]` |
| `include_aggregation_rows` | `false` | two rows with the columns' definitions, as MONICA understood them and as given |
| `precision` | `6` | significant digits of the numbers |

The defaults differ from MONICA 3's (which had no rows and no separator
unless they were set); the converter writes the old settings into the
document.

---

## Events: when a row is written

Each entry of `events` is `{"event": ..., "columns": [...]}` and produces one
section (or file). The event is one of

| Event | Meaning |
|---|---|
| `"daily"` | a row every day |
| `"monthly"` | a row per month, aggregated over the month |
| `"yearly"` | a row per year, aggregated over the year |
| `"run"` | one row, aggregated over the whole simulation |
| `"crop"` | a row per crop, aggregated from sowing to harvest |
| `"xxxx-03-31"` | a row on every date that matches; `xxxx` is any year, `xx` any month or day; a day beyond the month's end is its last day (`xxxx-xx-31`) |
| a workstep or crop event | a row when it happens: `"Sowing"`, `"Harvest"`, `"Cutting"`, `"MineralFertilization"`, `"OrganicFertilization"`, `"Tillage"`, `"Irrigation"`, `"AutomaticIrrigation"`, `"SetValue"`, `"emergence"`, `"anthesis"`, `"maturity"`, `"cereal-stem-elongation"`, `"Stage-1"`, `"Stage-2"`, ... |
| `["at", "Stage", "=", 2]` | a row each day the condition holds; short: `["Stage", "=", 2]`, also with layers: `[["Mois", 1], "<", 0.15]` |
| `["while", "Stage", "=", 5]` | aggregated over the days the condition holds |
| an object | `start`/`end` (the event is active between these dates), `from`/`to` (aggregate from one event or date to another), `at`, `while` |

Examples of the object form:

| Event | Meaning |
|---|---|
| `{"from": "Sowing", "to": "anthesis"}` | aggregated from sowing to anthesis |
| `{"start": "xxxx-05-01", "end": "xxxx-07-31", "at": "xxxx-xx-15"}` | on the 15th of May, June and July |
| `{"from": "Sowing", "to": "anthesis", "while": ["ETa/ETc", "<", 0.4]}` | aggregated from sowing to anthesis, on the days with drought stress |

The shortcuts are: `"daily"` = `{"at": "xxxx-xx-xx"}`, `"monthly"` =
`{"from": "xxxx-xx-01", "to": "xxxx-xx-31"}`, `"yearly"` = `{"from":
"xxxx-01-01", "to": "xxxx-12-31"}`, `"crop"` = `{"from": "Sowing", "to":
"Harvest"}`, `"run"` = from the first to the last day.

!!! tip

    With `file_per_event`, an event named by a word gets a file named after
    it (`sim-out_crop.csv`); one in the object or list form is numbered by
    its place in `events` (`sim-out_event-3.csv`) - give it a `"file"` of its
    own for a better name.

---

## Columns: what is written

A column is an **output id** - a name such as `"Yield"` or `"Mois"` - with
optional layers or an organ, an aggregation, and a display name:

| Column | Meaning |
|---|---|
| `"LAI"` | the value |
| `["Precip", "SUM"]` | aggregated over the event's period |
| `["Mois", 1]` | layer 1 (layers count from 1) |
| `["Mois", [1, 3]]` | layers 1 to 3, one column each (`Mois_1`, `Mois_2`, `Mois_3`) |
| `["Mois", [1, 3, "AVG"]]` | one value from layers 1 to 3 |
| `["Mois", {"depth": [0, 0.3]}]` | one value from the soil from 0 to 0.3 m, whatever the layers |
| `["Mois", [1, 9, "AVG"], "LAST"]` | layers 1 to 9 averaged each day, the last day of the period |
| `["OrgBiom", "Leaf"]` | an organ: `Root`, `Leaf`, `Shoot`, `Fruit`, `Struct`, `Sugar` |
| `["OrgBiom", "Leaf", "MAX"]` | an organ, aggregated |
| `"Date\|sowing"` | a display name: the column is called `sowing` |

Output ids are case-sensitive; operations and organs aren't.

### Aggregation over time

For an event with a period (`monthly`, `yearly`, `crop`, `run`, `from`/`to`,
`while`), each column is aggregated over the period:

| Operation | |
|---|---|
| `AVG` | the mean (the default for numbers) |
| `SUM` | the sum - for fluxes such as `Precip`, `Act_ET`, `Recharge`, `NLeach` |
| `MIN`, `MAX`, `MEDIAN` | |
| `FIRST`, `LAST` | the value on the first or the last day (use them for texts: `["Date", "LAST"]`, `["Crop", "FIRST"]`) |

For an event without a period (`daily`, a date, a workstep event) the
operation has no effect.

### Layers and depth ranges

A value per soil layer (`Mois`, `NO3`, `STemp`, `SOC`, ...) needs layers or a
depth range - without them it is written as 0, and MONICA warns about it. A **layer range** `[from, to, op]` gives one column per layer,
or with `op` one value:

| `op` | one value from the layers |
|---|---|
| `AVG` | the mean |
| `SUM` | the sum - for amounts per layer, e.g. `Nmin` [kgN ha-1] |
| `INT` | the integral: value × layer thickness, summed - for values per volume, e.g. `NO3` [kgN m-3] gives kgN m-2, `Mois` [m3 m-3] gives m of water |
| `MIN`, `MAX`, `MEDIAN`, `FIRST`, `LAST` | |

A **depth range** `{"depth": [from, to, op]}` (depths in m, or `[30, "cm"]`)
takes the parts of the layers between the two depths, whatever the layer
thickness - so the same output works with 10 cm and 5 cm layers. `op` is
`AVG` (by thickness, the default), `INT`, `SUM` (each layer adds its share),
`MIN`, `MAX`, `MEDIAN`, `FIRST` or `LAST`.

```jsonc
["Mois", {"depth": [0, 0.3]}],                            // mean moisture 0-30 cm [m3 m-3]
["Mois|water_0_90cm", {"depth": [0, [90, "cm"], "INT"]}], // water 0-90 cm [m]
["NO3|no3_0_30cm", {"depth": [0, 0.3, "INT"]}],           // nitrate-N 0-30 cm [kgN m-2]
["Nmin", {"depth": [0, 0.9, "SUM"]}]                      // mineralization 0-90 cm [kgN ha-1]
```

MONICA warns about a `SUM` over a depth of a value per volume (it grows with
thinner layers) and about an `INT` of a value that isn't per volume.
`RootDep` is the rooting depth in layers, `RootingDepth` in m.

### Any model value by its path

Besides the output ids, a column can name any value of the model by its
**path** - the same names as in the parameters:

```jsonc
"soil_moisture.actual_evapotranspiration",
["soil_column.layers.moisture", [1, 3]],
{"path": "current_crop_module.leaf_area_index", "name": "LAI"}
```

The object form has these keys:

| Key | |
|---|---|
| `path` | the model value, or an [output name](#your-own-output-names-libraryoutputs) |
| `name` | the column name (default: the path) |
| `unit` | the unit shown (default: the value's own) |
| `layers` | as above: `1`, `[1, 3]`, `[1, 3, "AVG"]`, `{"depth": [0, 0.3]}` |
| `organ` | for a value per organ: `root`, `leaf`, `shoot`, `fruit`, `struct`, `sugar` |
| `agg` | the aggregation over time |
| `round` | decimal places (also of a value aggregated over layers or a depth range) |
| `calc` | a calculation, see below |
| `missing` | what a value that isn't there is written as, see [below](#missing-values-missing) |

The paths start with the parts of the model: `soil_column` (and its
`layers`), `soil_moisture`, `soil_organic`, `soil_transport`,
`current_crop_module`, `climate_data.#last` (today's weather), and
`modules.<process>_drivers.<name>` for [modules](modules.md).

An organ can be named in the path too:
`current_crop_module.organ_biomass.leaf`.

### Derived values: `derived.*`

Some values aren't stored in the model but computed from it: the date's
parts, the crop's name, the yields, the soil's organic carbon per layer, the
pools of the organic layers. They have paths of their own under `derived.`
and are used like any other path:

```jsonc
"derived.crop.primary_yield",
["derived.soil.organic_carbon", {"depth": [0, 0.3]}],
{"path": "derived.crop.organ_biomass", "organ": "leaf", "round": 1},
{"path": "derived.date.day_of_year", "cast": "INT"}
```

The complete list, with units, is at the end of the
[format 2 reference](../../parameters/format2_reference.md#derived-values-output-paths).
They aren't rounded; MONICA 3's output ids round them as before (`Yield` is
`{"path": "derived.crop.primary_yield", "round": 1}`).

### Calculations: `calc`

A column in the object form can calculate with other values:

```jsonc
{"path": "soil_moisture.actual_evapotranspiration", "name": "ETa/ET0", "unit": "1",
 "calc": [["/", "soil_moisture.reference_evapotranspiration"]], "agg": "AVG"},
{"path": "climate_data.#last.tmax", "name": "hot_days", "unit": "d",
 "calc": [">=", 30], "agg": "SUM"}
```

`calc` is a list of steps applied left to right, without precedence; a single
step may be written without the outer list. A step is `[operator, operand]`
or `[function]`, with the operators and functions of the
[climate columns](run_and_climate.md#calculations-calc) (comparisons give 1 or
0). An operand is a number or another output in any column form - also an
object with its own `calc`, which is how to write brackets. The steps are
applied each day; the aggregation over time (`agg`) then works on the
results. Values per layer are combined layer by layer.

The arithmetic follows IEEE: a division by zero gives `inf`, `0/0` gives
`NaN`, and the CSV shows them.

**The conditional step** `["?", then, else]`: where the value so far isn't 0
(a comparison gives 1 or 0), `then`, otherwise `else` - each a number or an
output. A ratio without a division by zero:

```jsonc
{"path": "Pot_ET", "name": "ETa/ETc", "round": 2,
 "calc": [[">", 0], ["?", {"path": "Act_ET", "calc": ["/", "Pot_ET"]}, 1]]}
```

### Missing values: `missing`

A value that isn't there - no crop yet, a layer below the soil profile, an
organ the species doesn't have - is written as `missing` says:

| `missing` | written | in a layer aggregate (`AVG`, `SUM`, ...) |
|---|---|---|
| `0` (the default, as MONICA 3) | 0 | counts as 0 |
| a number, e.g. `-9999` | that number | left out |
| `"NaN"` | `NaN` | left out |
| `null` | an empty cell (`null` in JSON) | left out; the aggregation over time leaves it out too |
| `"last"` | for a layer: the value of the last layer there is | left out |

```jsonc
{"path": "LAI", "missing": null, "agg": "AVG"}   // the average LAI of the days with a crop
```

In a `calc` a missing value stays missing (also through the branch a `"?"`
takes, not through the other one), and the result is written as `missing`
says - `LAI + 1` without a crop is not 1.

### Your own output names: `library.outputs`

An output id such as `Mois` or `Yield` is a **name** for a column. MONICA 4
has MONICA 3's names built in, and a document can define more - or redefine
one - in `library.outputs`: name → definition, where a definition is a column
object (the keys above, and `description`):

```jsonc
"library": {
  "outputs": {
    "Yield_t":    {"path": "Yield", "calc": ["/", 1000], "unit": "t ha-1", "round": 2},
    "Water_0_30": {"path": "Mois", "layers": {"depth": [0, 0.3, "INT"]}, "round": 4,
                   "description": "plant-available water storage 0-30 cm [m]"},
    "ETa/ET0":    {"path": "Act_ET", "calc": ["/", "ET0"], "unit": "1", "round": 3},
    "Mois":       {"path": "Mois", "round": 2}   // the built-in Mois, rounded to 2 digits
  }
}
```

The names are then used like any output id:

```jsonc
{"event": "crop", "columns": ["Crop", ["Yield_t", "LAST"], ["Water_0_30", "AVG"]]},
{"event": "daily", "columns": ["Date", "ETa/ET0", ["Mois", [1, 3]]]}
```

(`ETa/ET0` is daily here: on a day with `ET0` = 0 the ratio is `NaN` or `inf`,
and an average over the crop's days would be too.)

- **`path`** is a path into the model or another output's name. A name
  brings its definition along (rounding, unit, layers, `calc`), which the
  definition's other keys then change.
- **Where a name is looked up:** in the document's `library.outputs`, then in
  MONICA's built-in names, then as a path. A definition may use its own name
  for the built-in one (`"Mois"` above). One that comes back to itself
  (`A` → `B` → `A`) is left out with a message.
- **With a `calc`** the value and its operands are read unrounded and only the result is
  rounded, as `round` says; the column has no unit unless `unit` gives one. A
  name's own `calc` comes first, then the steps of the column that uses it.
- **Everywhere an output id goes:** in the array form (`["Yield_t", "MAX"]`,
  `["Water_0_30", "AVG"]`), as an operand of a `calc`, as a column object's
  `path`, in a [`SetValue`](rotations_and_worksteps.md) workstep. A display
  name works as with any id: `"Yield_t|yield"`.
- **Files to share:** `library.outputs` may also be a file,
  `{"include": "my-outputs.jsonc"}` (relative to the document; it holds name
  → definition), or a list of definitions and files - a later definition of
  a name replaces an earlier one:

    ```jsonc
    "outputs": [{"include": "../common/outputs.jsonc"}, {"Yield_t": {"path": "Yield", "calc": ["/", 1000]}}]
    ```

A definition is checked when the document is read (it needs a `path`, only
the keys above); whether its path and `calc` work is checked when a column
uses it.

The built-in names are defined the same way, in
[`outputs.jsonc`](https://github.com/zalf-rpm/monica/blob/simplify_copilot/odin/monica/io/outputs.jsonc),
which is built into MONICA: a path plus rounding, e.g.
`"Act_ET": {"path": "soil_moisture.actual_evapotranspiration", "round": 1, "unit": "mm"}`,
a [derived value](#derived-values-derived) (`"Yield": {"path": "derived.crop.primary_yield", "round": 1}`)
or a `calc` (`Pot_ET`, `ETa/ETc`). They give exactly MONICA 3's values.
Unlike your own definitions, they don't round a value aggregated over layers
or a depth range (as in MONICA 3). The organic outputs (`SOMf`, `Nmin`,
`OrgN`, ...) have `"missing": "last"`: below the organic layers they repeat
the last organic layer's value, as MONICA 3 did - except that a layer range
past them now has as many values as columns (MONICA 3 wrote fewer, and the
row's later columns shifted).

!!! note

    An unknown output id or path is left out with a message, e.g.
    `parse_output_ids: ignoring output "Tavgg" - no field "Tavgg" on Monica_Model`.
    (MONICA 3 left it out silently.)

---

## Common output ids

The complete list, with every name's path, rounding and unit, is MONICA's
[`outputs.jsonc`](https://github.com/zalf-rpm/monica/blob/simplify_copilot/odin/monica/io/outputs.jsonc)
(the computed ones: [`build_output.odin`](https://github.com/zalf-rpm/monica/blob/simplify_copilot/odin/monica/io/build_output.odin));
the MONICA 3 documentation describes them by topic. The output ids are the
same in MONICA 3 and 4.

| Id | Unit | |
|---|---|---|
| `Date`, `Year`, `Month`, `DOY` | | the date |
| `Crop` | | the crop's name |
| `CM-count` | | the number of the cultivation method |
| `Stage` | | the development stage (from 1) |
| `TempSum` | °C d | temperature sum |
| `AbBiom` | kgDM ha-1 | aboveground biomass |
| `OrgBiom` (organ) | kgDM ha-1 | biomass of an organ |
| `Yield`, `SecondaryYield` | kgDM ha-1 | primary and secondary yield |
| `LAI` | m2 m-2 | leaf area index |
| `Height` | m | crop height |
| `RootingDepth`, `EffRootDep` | m | rooting depth, effective rooting depth |
| `AbBiomN`, `YieldN` | kgN ha-1 | N in the aboveground biomass, in the yield |
| `Protein` | kg kg-1 | raw protein concentration |
| `ActNup`, `SumNUp` | kgN ha-1 | N uptake, cumulated |
| `NFixed` | kgN ha-1 | biologically fixed N |
| `Tra`, `TraDef` | mm, 0-1 | transpiration, transpiration deficit (water stress) |
| `ETa/ETc` | | actual / potential evapotranspiration |
| `NDef`, `HeatRed`, `FrostRed`, `OxRed` | 0-1 | stress factors: N, heat, frost, oxygen |
| `GPP`, `NPP`, `Ra` | kgC ha-1 | gross and net primary production, autotrophic respiration |
| `Mois` (layers) | m3 m-3 | soil moisture |
| `PASW` (layers) | m3 m-3 | plant-available soil water |
| `STemp` (layers), `SurfTemp` | °C | soil and surface temperature |
| `NO3`, `NH4`, `NO2`, `Carb` (layers) | kgN m-3 | nitrate, ammonium, nitrite, urea |
| `N` (layers) | kgN m-3 | mineral N |
| `Nmin` (layers) | kgN ha-1 | net N mineralization |
| `SOC` (layers) | kgC kg-1 | soil organic carbon |
| `SOC-X-Y` (layers) | gC m-2 | soil organic carbon |
| `Precip`, `Irrig` | mm | precipitation, irrigation |
| `ET0`, `Act_ET`, `Act_Ev` | mm | reference and actual evapotranspiration, actual evaporation |
| `Infilt`, `RunOff`, `Recharge` | mm | infiltration, surface runoff, groundwater recharge |
| `PercolationRate`, `CapillaryRise` (layers) | mm | |
| `SnowD`, `FrostD` | mm, m | snow depth, frost depth |
| `Groundw` | m | groundwater depth |
| `NLeach` | kgN ha-1 | N leaching |
| `NFert` | kgN ha-1 | mineral N fertilization |
| `N2O`, `NH3`, `Denit` | kgN ha-1 | N2O, NH3 volatilization, denitrification |
| `NEP`, `NEE`, `Rh` | kgC ha-1 | net ecosystem production and exchange, heterotrophic respiration |
| `Tmin`, `Tavg`, `Tmax` / `Precip` / `Globrad` / `Wind` / `Relhumid` / `Sunhours` | °C / mm / MJ m-2 / m s-1 / % / h | today's weather |
| `AtmCO2` | ppm | atmospheric CO2 |
