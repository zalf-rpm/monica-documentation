# MONICA for AI agents

This page is written for AI agents (and for anyone who wants the short version): how to **write a MONICA 4 simulation document, run it, check it and read its results**, with the rules that matter most and where to look up everything else. It is self-contained; the links lead to the full documentation.

Machine-readable entry points

- [`llms.txt`](https://zalf-rpm.github.io/monica-documentation/latest/llms.txt): the index of this documentation for language models ([llmstxt.org](https://llmstxt.org)), with a link to the Markdown version of every page. Every page is also available as Markdown: replace the trailing `/` of its address with `/index.md` (this page: [`agents/index.md`](https://zalf-rpm.github.io/monica-documentation/latest/agents/index.md)).
- `monica-run schema FILE` writes the JSON Schema of the input format: every key, its type, unit and description. Use it to validate a document before running it.

______________________________________________________________________

## What MONICA is

MONICA is a process-based agro-ecosystem model. It simulates one field (1 m², by default 2 m of soil in 20 layers of 10 cm) in **daily time steps**: crop growth and yield, soil water, soil temperature, nitrogen and carbon dynamics, under a given weather series, soil and management (sowing, fertilization, irrigation, tillage, harvest). Inputs: daily weather, the site and its soil, the crop rotation with its worksteps, model parameters. Outputs: CSV tables of any model value per day, month, year, crop or event.

**Versions.** This page is for **MONICA 4** (`monica-run -v` prints `4.x`). It reads one JSON document per simulation, *format 2* (`"format": "monica/2"`). MONICA 3 (versions 3.x, C++) uses three files, `sim.json`, `crop.json` and `site.json`, with other names: its documentation is the [MONICA 3 documentation](https://zalf-rpm.github.io/monica-documentation/3.7/). MONICA 4 still runs MONICA 3 files, but new documents should be format 2.

______________________________________________________________________

## What you need

|                   |                                                                                                                                                                                                                                                                                                                                                                                       |
| ----------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `monica-run`      | the program. Release packages (ZIP for Linux x86-64 and Windows x64) are on the [releases page](https://github.com/zalf-rpm/monica/releases): unpack, the programs are in `bin/`. [Installation](https://zalf-rpm.github.io/monica-documentation/latest/user_guide/installation/release_packages/index.md)                                                                            |
| monica-parameters | the parameter files of crops, crop residues and fertilizers, included by path (`crops/wheat.json`). The release package contains them in `monica-parameters/`, next to `bin/`; otherwise clone the branch `format2` of [zalf-rpm/monica-parameters](https://github.com/zalf-rpm/monica-parameters/tree/format2) and set the environment variable `MONICA_PARAMETERS` to its directory |
| weather data      | a CSV file with one row per day, covering the whole simulation period                                                                                                                                                                                                                                                                                                                 |

MONICA itself needs nothing else: the general model parameters and the soil tables are built in.

______________________________________________________________________

## The workflow

1. **Write the document** (`sim.jsonc`): the sections below. Start from the [complete example](#a-complete-example) and change it.
1. **Check it without running:** `monica-run resolve sim.jsonc resolved.jsonc` reads every include, applies every default and override, converts every value into MONICA's unit and writes the result. It stops with an error at the first problem. Read `resolved.jsonc` to see what MONICA will really simulate.
1. **Run it:** `monica-run sim.jsonc`. The results go to `output.file` (relative to the document), or to stdout without one; `-o FILE` overrides both. Errors and warnings go to stderr. Exit code 0: ran and wrote its results; 1: an error.
1. **Read the CSV** (format [below](#reading-the-results)) and check plausibility (yields, sowing and harvest dates, stress factors).
1. **Change and repeat.** One document is one simulation; for scenarios, write one document per scenario (a script that changes a template document is the usual way) and run each.

```
export MONICA_PARAMETERS=$HOME/monica-parameters   # if not using a release package
monica-run resolve sim.jsonc resolved.jsonc        # check
monica-run sim.jsonc                               # run
monica-run --log debug sim.jsonc                   # run, with what MONICA does (files read, worksteps)
```

______________________________________________________________________

## A complete example

Winter wheat and silage maize in rotation at Hohenfinow (Germany), 1991-1996, with mineral fertilization, an automatic harvest, tillage after the harvest, and three output tables. Save it as `sim.jsonc` next to `climate.csv`.

```
{
  "format": "monica/2",
  "run": {"start": "1991-01-01", "end": "1996-12-31"},

  // header iso-date,tmin,tavg,tmax,precip,globrad,relhumid,wind
  // in MONICA's units: no CSV options needed
  "climate": {"files": "climate.csv"},

  "site": {
    "latitude": 52.8,
    "elevation": [50, "m"],
    "soil_profile": [
      {"thickness": [30, "cm"], "ka5_texture_class": "Sl2", "organic_carbon": [0.8, "%"], "bulk_density": [1.45, "g cm-3"]},
      {"ka5_texture_class": "Sl2", "organic_carbon": [0.1, "%"], "bulk_density": [1.55, "g cm-3"]}
    ]
  },

  "library": {
    "crops": {
      "WW": {
        "is_winter_crop": true,
        "species": {"include": "crops/wheat.json"},
        "cultivar": {"include": "crops/wheat/winter-wheat.json"},
        "residue": {"include": "crop-residues/wheat.json"}
      },
      "SM": {
        "species": {"include": "crops/maize.json"},
        "cultivar": {"include": "crops/maize/silage-maize.json"},
        "residue": {"include": "crop-residues/maize.json"}
      }
    },
    "mineral_fertilizers": {"AN": {"include": "mineral-fertilizers/AN.json"}}
  },

  "rotation": [
    {"worksteps": [
      {"date": "0000-10-01", "type": "Sowing", "crop": "WW"},
      {"date": "0001-03-20", "type": "MineralFertilization", "fertilizer": "AN", "amount": [60, "kgN ha-1"]},
      {"date": "0001-05-05", "type": "MineralFertilization", "fertilizer": "AN", "amount": [60, "kgN ha-1"]},
      {"type": "AutomaticHarvest", "harvest_time": "maturity", "latest_date": "0001-08-20"},
      {"type": "Tillage", "after": "Harvest", "days": 3, "depth": [20, "cm"]}
    ]},
    {"worksteps": [
      {"date": "0001-04-25", "type": "Sowing", "crop": "SM", "plant_density": 10},
      {"date": "0001-05-01", "type": "MineralFertilization", "fertilizer": "AN", "amount": [120, "kgN ha-1"]},
      {"date": "0001-09-20", "type": "Harvest"}
    ]}
  ],

  "output": {
    "file": "sim-out.csv",
    "file_per_event": true,
    "events": [
      {"event": "crop", "columns": ["crop.name", ["date|sowing", "FIRST"], ["date|harvest", "LAST"],
                                     ["crop.yield", "LAST"], ["crop.aboveground_biomass", "MAX"],
                                     ["crop.water_stress", "AVG"], ["crop.n_stress", "AVG"]]},
      {"event": "yearly", "columns": ["date.year", ["weather.precipitation", "SUM"], ["water.et_actual", "SUM"],
                                      ["water.recharge", "SUM"], ["nitrogen.leaching", "SUM"]]},
      {"event": "daily", "columns": ["date", "crop.name", "crop.stage", "crop.lai", "crop.aboveground_biomass",
                                     ["soil.moisture", {"depth": [0, 0.3]}], ["soil.no3", {"depth": [0, 0.9, "INT"]}]]}
    ]
  }
}
```

`climate.csv` (one row per day, every day from `run.start` to `run.end`):

```
iso-date,tmin,tavg,tmax,precip,globrad,relhumid,wind
1991-01-01,-1.5,-0.6,1,0,0.52,90,6.7
1991-01-02,0,2.8,6,0,0.52,85,12.8
...
```

The run writes `sim-out_crop.csv`, `sim-out_yearly.csv` and `sim-out_daily.csv`. `sim-out_crop.csv`:

```
crop.name,sowing,harvest,crop.yield,crop.aboveground_biomass,crop.water_stress,crop.n_stress
[],[],[],[kgDM ha-1],[kgDM ha-1],[0-1],[0-1]
wheat/winter wheat,1991-10-01,1992-07-23,2746.39,13390.3,0.0620436,0.001264
maize/silage maize,1993-04-25,1993-09-20,1106.19,1188.7,0.0415758,0
wheat/winter wheat,1993-10-01,1994-07-24,6299.16,16048.2,0.0258136,0.0676075
...
```

Note the dates: the maize cultivation method starts when the wheat's is done (after its harvest in 1992), so its year `0001` is 1993.

______________________________________________________________________

## The document

A document is a JSON object; only `"format": "monica/2"` is required, every other section has defaults. [Configuration overview](https://zalf-rpm.github.io/monica-documentation/latest/user_guide/configuration/overview/index.md)

| Section      | Content                                                                                                                                                                    | Details                                                                                                                                              |
| ------------ | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ---------------------------------------------------------------------------------------------------------------------------------------------------- |
| `format`     | `"monica/2"`                                                                                                                                                               |                                                                                                                                                      |
| `run`        | `start`, `end` (`"YYYY-MM-DD"`); default: the whole climate data                                                                                                           | [Run and climate](https://zalf-rpm.github.io/monica-documentation/latest/user_guide/configuration/run_and_climate/index.md)                          |
| `climate`    | `files` (path or list, relative to the document) and `csv` (how to read them)                                                                                              | [Run and climate](https://zalf-rpm.github.io/monica-documentation/latest/user_guide/configuration/run_and_climate/index.md)                          |
| `site`       | `latitude`, `elevation`, `slope`, `n_deposition`, `layer_thickness`, `number_of_layers`, `soil_profile`, groundwater                                                       | [Site and soil](https://zalf-rpm.github.io/monica-documentation/latest/user_guide/configuration/site_and_soil/index.md)                              |
| `parameters` | model parameter sets: `simulation`, `crop_module`, `environment`, `soil_moisture`, `soil_organic`, `soil_temperature`, `soil_transport`; a missing set is MONICA's default | [Model parameters](https://zalf-rpm.github.io/monica-documentation/latest/user_guide/configuration/parameters/index.md)                              |
| `library`    | `crops`, `mineral_fertilizers`, `organic_fertilizers` by your own ids; `outputs`: your own output names                                                                    | [Library, rotations and worksteps](https://zalf-rpm.github.io/monica-documentation/latest/user_guide/configuration/rotations_and_worksteps/index.md) |
| `rotation`   | list of cultivation methods, each `{"worksteps": [...]}`; repeats until the end. `rotations`: several, each with its period                                                | [Library, rotations and worksteps](https://zalf-rpm.github.io/monica-documentation/latest/user_guide/configuration/rotations_and_worksteps/index.md) |
| `output`     | `file`, `file_per_event`, `csv`, `events`                                                                                                                                  | [Outputs](https://zalf-rpm.github.io/monica-documentation/latest/user_guide/configuration/outputs/index.md)                                          |

Every key and its unit: [format 2 reference](https://zalf-rpm.github.io/monica-documentation/latest/parameters/format2_reference/index.md).

______________________________________________________________________

## Rules that prevent most errors

**Syntax and names**

- Name the file `.jsonc` to use `//` comments and trailing commas. A `.json` file must be strict JSON.
- Names are **snake_case** (`is_winter_crop`, `organic_carbon`). Values that are names keep their spelling: workstep types (`"Sowing"`, `"MineralFertilization"`), output names (`"crop.yield"`, `"soil.moisture"`), climate elements (`"tmin"`). *Fertilizer* with a *z*.
- **Unknown keys are errors** (with a "did you mean"). Don't invent keys: take them from the [format 2 reference](https://zalf-rpm.github.io/monica-documentation/latest/parameters/format2_reference/index.md) or the schema. Your own data goes into keys starting with `x-`, which MONICA ignores.
- MONICA 3 names (`"Latitude"`, `"SoilOrganicCarbon"`, `"Seed"`, `"MineralFertiliserApplication"`) are still read, with a warning. Don't write them.

**Values and units**

- A bare number is in the parameter's unit (see the reference). Safer: give the unit, `[30, "cm"]`, `[80, "kgN ha-1"]`, `[1.45, "g cm-3"]`; MONICA converts it, and an incompatible unit is an error.
- **Shares are fractions (0-1)**, also `organic_carbon` (`0.008`, or `[0.8, "%"]`), `min_asw`/`max_asw`, `export_share`, `initial_moisture_of_fc`. `0.8` for organic carbon means 80 %.
- Dates are `"YYYY-MM-DD"`.

**Climate**

- Required per day: `tmin`, `tmax` (°C), `precip` (mm), `globrad` (MJ m-2 d-1) or `sunhours` (h). Used if present: `tavg`, `relhumid` (%), `wind` (m s-1), `co2` (ppm) and others.
- A file whose header names these elements (`iso-date` for `YYYY-MM-DD` dates), comma-separated, in these units, needs no `csv` options. Otherwise map the columns: `"csv": {"separator": ";", "columns": {"tmax": "Tx", "globrad": {"from": "Rs", "unit": "J/cm2"}, "date": {"from": "Datum", "pattern": "DD.MM.YYYY"}}}`. `columns` is keyed by MONICA's element.
- Every day from `run.start` to `run.end` must be in the data; a gap is an error naming the day.
- A warning *tmin > tmax* usually means swapped columns or a wrong unit.

**Soil**

- Each horizon needs a texture (`ka5_texture_class`, e.g. `"Sl2"`, `"Ls3"`, `"Ut3"`, or `sand` and `clay` as fractions), a density (`bulk_density` or `raw_density`) and organic matter (`organic_carbon` or `organic_matter`). Field capacity, wilting point and pore volume are calculated if not given.
- Horizons are listed from the top; their thickness should be a multiple of `layer_thickness` (default 0.1 m). The last horizon fills the profile down to `number_of_layers` (default 20, i.e. 2 m).

**Crops and management**

- A crop is `species` + `cultivar` + `residue`, each usually `{"include": "<path in monica-parameters>"}`, e.g. `crops/wheat.json`, `crops/wheat/winter-wheat.json`, `crop-residues/wheat.json`. Use only files that exist: list the directories `crops/`, `crops/<species>/`, `crop-residues/`, `mineral-fertilizers/`, `organic-fertilizers/` of monica-parameters. Common ones: `wheat/winter-wheat`, `wheat/spring-wheat`, `barley/winter-barley`, `barley/spring-barley`, `rye/winter-rye`, `maize/grain-maize`, `maize/silage-maize`, `rape/winter-rape`, `triticale/winter-triticale`, `potato/moderately-early-potato`, `soybean/<maturity group>`; fertilizers `mineral-fertilizers/AN.json` (ammonium nitrate), `U.json` (urea), `organic-fertilizers/CAS.json` (cattle slurry), `CAM.json` (cattle manure) and others.
- To change crop parameters, keep the include and add `"override": {"key": value}` with format 2 names.
- Set `"is_winter_crop": true` for winter crops.
- **Relative dates** (`"0000-10-01"`, `"0001-07-27"`): the year is the offset from the year in which the cultivation method starts; such methods repeat with the rotation. **Absolute dates** (`"1993-05-04"`) run once. A cultivation method starts when the previous one has finished (its last workstep), so a winter crop's harvest is in `0001`, and the next method's `0000` is the year of that harvest.
- Every crop needs a harvest: `Harvest` on a date, or `AutomaticHarvest` with `latest_date`. Without one, the crop stays in the field until the end of the simulation and the rotation doesn't move on.
- Worksteps without a date: `AutomaticSowing` (window `earliest_date`/`latest_date` plus weather and soil conditions), `AutomaticHarvest`, `{"after": "Harvest", "days": 3}`, `NDemandFertilization` with `stage`, `AutomaticIrrigation`.
- Amounts: mineral N in `kgN ha-1`, organic fertilizer in `kgFM ha-1` (fresh matter), irrigation in `mm`, depths in `m` or with a unit.

**Outputs**

- Without an `output` section with `events`, MONICA runs and writes nothing: always give `events`.
- An event is `"daily"`, `"monthly"`, `"yearly"`, `"crop"` (sowing to harvest), `"run"`, a date pattern (`"xxxx-06-30"`), or a workstep or crop event (`"Harvest"`, `"anthesis"`, `"maturity"`).
- Over a period, give each column an aggregation: `["weather.precipitation", "SUM"]` for fluxes, `"AVG"` (the default), `"MAX"`, `"FIRST"`/`"LAST"` for texts and states (`["crop.yield", "LAST"]`, `["date", "LAST"]`).
- Values per soil layer (`soil.moisture`, `soil.no3`, `soil.temperature`, `soil.soc`, ...) need layers (`["soil.moisture", [1, 3]]`, from 1) or a depth (`["soil.moisture", {"depth": [0, 0.3]}]`); without, they are 0 and MONICA warns.
- Use the readable output names (`crop.lai`, `water.et_actual`). MONICA 3's names (`LAI`, `Act_ET`, `Mois`) work only with `"library": {"outputs": {"include": "monica:monica3"}}`; without it MONICA leaves them out and names the readable one on stderr.
- **The stresses** (`crop.water_stress`, `crop.n_stress`, ...) are 0 = no stress, 1 = the process stops - the opposite of MONICA 3's factors (`TraDef`, `NDef`: 1 = no stress).
- Output names are case-sensitive. An unknown one is left out with a message on stderr; check stderr.
- Shortcuts give a whole event: `"monica:crop-summary"` (one row per crop), `"monica:water-balance"` (yearly; closes row by row), `"monica:weather"`, `"monica:crop-daily"` - as entries of `events`, e.g. `"events": ["monica:crop-summary", {"include": "monica:water-balance", "event": "daily"}]`.

______________________________________________________________________

## Reading the results

Each table (or file with `file_per_event`) has a header row with the column names, then a row with the units in brackets, then the data. Without `file_per_event`, all tables are in one file, each headed by a line with the event's name in quotes (`"crop"`). Missing values are written as `0` by default (`"missing"` changes it, see [Outputs](https://zalf-rpm.github.io/monica-documentation/latest/user_guide/configuration/outputs/#missing-values-missing)).

```
import pandas as pd
crop = pd.read_csv("sim-out_crop.csv", skiprows=[1])   # skip the units row
```

Output names used most (MONICA 3's in the last column):

| Name                                                                                                                      | Unit       |                                                                      | MONICA 3                                                 |
| ------------------------------------------------------------------------------------------------------------------------- | ---------- | -------------------------------------------------------------------- | -------------------------------------------------------- |
| `date`, `date.year`, `crop.name`, `crop.stage`                                                                            |            | date, crop name, development stage (from 1)                          | `Date`, `Year`, `Crop`, `Stage`                          |
| `crop.yield`, `crop.aboveground_biomass`                                                                                  | kgDM ha-1  | primary yield, aboveground biomass                                   | `Yield`, `AbBiom`                                        |
| `crop.lai`                                                                                                                | m2 m-2     | leaf area index                                                      | `LAI`                                                    |
| `crop.water_stress`, `crop.n_stress`, `crop.heat_stress`, `crop.frost_stress`, `crop.oxygen_stress`                       | 0-1        | stresses (0 = no stress): water, nitrogen, heat, frost, waterlogging | 1 - `TraDef`, `NDef`, `HeatRed`, `FrostRed`, `OxRed`     |
| `weather.precipitation`, `water.irrigation`, `water.et_actual`, `water.et0`, `water.recharge`, `water.runoff`             | mm         | water fluxes (aggregate with `SUM`)                                  | `Precip`, `Irrig`, `Act_ET`, `ET0`, `Recharge`, `RunOff` |
| `nitrogen.leaching`, `nitrogen.fertilizer_mineral`, `nitrogen.n2o`, `nitrogen.volatilization`, `nitrogen.denitrification` | kgN ha-1   | nitrogen fluxes                                                      | `NLeach`, `NFert`, `N2O`, `NH3`, `Denit`                 |
| `soil.moisture`                                                                                                           | m3 m-3     | soil moisture (layers or depth)                                      | `Mois`                                                   |
| `soil.no3`, `soil.nh4`                                                                                                    | kgN m-3    | mineral N (layers or depth; `INT` over a depth gives kgN m-2)        | `NO3`, `NH4`                                             |
| `soil.soc`                                                                                                                | kgC kg-1   | soil organic carbon (layers or depth)                                | `SOC`                                                    |
| `weather.tmin`, `weather.tavg`, `weather.tmax`, `weather.radiation`                                                       | °C, MJ m-2 | the day's weather                                                    | `Tmin`, `Tavg`, `Tmax`, `Globrad`                        |

The complete list: [Outputs](https://zalf-rpm.github.io/monica-documentation/latest/user_guide/configuration/outputs/#common-output-names). Any model value can also be written by its path, e.g. `"soil_moisture.actual_evapotranspiration"`.

Results are simulated values: state the site, the period, the weather and that default parameters were used when you report them.

______________________________________________________________________

## Error messages

Errors name the place in the document. Fix the named key and run again.

| Message                                                                                     | Cause                                                                         |
| ------------------------------------------------------------------------------------------- | ----------------------------------------------------------------------------- |
| `format 2: site: unknown key 'latitud' - did you mean 'latitude'?`                          | misspelled or invented key                                                    |
| `format 2: library.crops.WW.cultivar: couldn't include '.../crops/wheat/winter-wheet.json'` | the file doesn't exist in monica-parameters (or `MONICA_PARAMETERS` is wrong) |
| `format 2: rotation[1].worksteps[1].amount: 'kg' doesn't fit 'kgN ha-1'`                    | incompatible unit                                                             |
| `Error parsing JSON (sim.json:2:26): ...`                                                   | syntax error, or comments in a `.json` file                                   |
| `Climate data warning: tmin > tmax on 2 day(s) ...`                                         | a warning, not an error; check the column mapping if there are many           |

More: [Troubleshooting](https://zalf-rpm.github.io/monica-documentation/latest/user_guide/troubleshooting/troubleshooting_installation/index.md).

______________________________________________________________________

## Other ways to run MONICA

- **Many runs, as a service:** `monica-zmq-server` and the Docker image `zalfrpm/monica-cluster` take format 2 documents as requests and send the results back as JSON. [MONICA servers](https://zalf-rpm.github.io/monica-documentation/latest/user_guide/advanced/monica_server/index.md), [Docker](https://zalf-rpm.github.io/monica-documentation/latest/user_guide/how_to_run/docker/index.md).
- **Two crops on one field:** `intercrops` ([Intercropping](https://zalf-rpm.github.io/monica-documentation/latest/user_guide/configuration/intercropping/index.md)). It is a *research extension*: only light competition and the soil water are coupled, nitrogen and everything else is simulated per crop. Use it only when asked for intercropping, set `k_t` and `k_s`, and report its limits with the results.
- **MONICA 3 files:** `monica-run sim.json` runs them; `monica-run convert sim.json new.jsonc` converts them into one format 2 document. [Converting from MONICA 3](https://zalf-rpm.github.io/monica-documentation/latest/user_guide/configuration/converting_from_monica_3/index.md)

______________________________________________________________________

## Where to look things up

| Question                                          | Page                                                                                                                                                 |
| ------------------------------------------------- | ---------------------------------------------------------------------------------------------------------------------------------------------------- |
| every key, its type, unit, default and old name   | [format 2 reference](https://zalf-rpm.github.io/monica-documentation/latest/parameters/format2_reference/index.md), or `monica-run reference FILE`   |
| the JSON Schema (for validating a document)       | `monica-run schema FILE`                                                                                                                             |
| what a model parameter means                      | [Parameter reference](https://zalf-rpm.github.io/monica-documentation/latest/parameters/overview/index.md)                                           |
| climate files, CSV options, calculated columns    | [Run and climate](https://zalf-rpm.github.io/monica-documentation/latest/user_guide/configuration/run_and_climate/index.md)                          |
| soil, layers, pedotransfer functions, groundwater | [Site and soil](https://zalf-rpm.github.io/monica-documentation/latest/user_guide/configuration/site_and_soil/index.md)                              |
| every workstep and its keys                       | [Library, rotations and worksteps](https://zalf-rpm.github.io/monica-documentation/latest/user_guide/configuration/rotations_and_worksteps/index.md) |
| events, columns, aggregation, calculations        | [Outputs](https://zalf-rpm.github.io/monica-documentation/latest/user_guide/configuration/outputs/index.md)                                          |
| the processes MONICA simulates                    | [Model science](https://zalf-rpm.github.io/monica-documentation/latest/model_science/soil_processes/overview/index.md)                               |
| examples                                          | `projects/` in the release package                                                                                                                   |
