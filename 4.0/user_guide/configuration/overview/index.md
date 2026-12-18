# Configuring MONICA 4: format 2

MONICA 4 describes a simulation in **one document**, called *format 2*. One file holds everything that MONICA 3 spread over `sim.json`, `crop.json` and `site.json`: the simulation period, the climate data, the site and its soil, the model parameters, the crops and fertilizers, the management, and the outputs.

Coming from MONICA 3?

MONICA 4 still runs `sim.json` + `crop.json` + `site.json` unchanged, and it converts them into one format 2 document for you: `monica-run convert sim.json sim.jsonc`. See [Converting from MONICA 3](https://zalf-rpm.github.io/monica-documentation/latest/user_guide/configuration/converting_from_monica_3/index.md). The MONICA 3 formats are documented in the [MONICA 3 documentation](https://zalf-rpm.github.io/monica-documentation/3.7/).

______________________________________________________________________

## A complete example

The following document is a complete simulation: winter wheat after winter wheat at Hohenfinow (Germany) from 1991 to 1993, with one mineral fertilizer application per year and the yield of each crop as the output.

```
{
  "format": "monica/2",
  "run": {"start": "1991-01-01", "end": "1993-12-31"},

  // the weather, relative to this file
  "climate": {
    "files": "climate.csv",
    "csv": {
      "separator": ";",
      "header_lines": 2,
      "columns": {
        "date": {"from": "DE-date", "pattern": "DD.MM.YYYY"},
        "globrad": {"unit": "J/cm2"}
      }
    }
  },

  "site": {
    "latitude": 52.8,
    "soil_profile": [
      {"thickness": [30, "cm"], "ka5_texture_class": "Sl2", "organic_carbon": [0.8, "%"], "raw_density": [1446, "kg m-3"]},
      {"thickness": [170, "cm"], "ka5_texture_class": "Sl2", "organic_carbon": [0.1, "%"], "raw_density": [1446, "kg m-3"]}
    ]
  },

  // crops and fertilizers, referred to by their ids
  "library": {
    "crops": {
      "WW": {
        "is_winter_crop": true,
        "species": {"include": "crops/wheat.json"},
        "cultivar": {"include": "crops/wheat/winter-wheat.json"},
        "residue": {"include": "crop-residues/wheat.json"}
      }
    },
    "mineral_fertilizers": {"AN": {"include": "mineral-fertilizers/AN.json"}}
  },

  // the management: dates relative to the year of sowing (0000) and the next (0001)
  "rotation": [
    {"worksteps": [
      {"date": "0000-10-01", "type": "Sowing", "crop": "WW"},
      {"date": "0001-04-01", "type": "MineralFertilization", "fertilizer": "AN", "amount": [80, "kgN ha-1"]},
      {"date": "0001-08-01", "type": "Harvest"}
    ]}
  ],

  "output": {
    "file": "minimal-out.csv",
    "events": [
      {"event": "crop", "columns": ["crop.name", ["date|sowing", "FIRST"], ["date|harvest", "LAST"], ["crop.yield", "LAST"]]}
    ]
  }
}
```

Run it with

```
monica-run minimal.jsonc
```

and `minimal-out.csv` contains one row per crop:

```
"crop"
Crop,sowing,harvest,Yield
[],[],[],[kgDM ha-1]
wheat/winter wheat,1991-10-01,1992-08-01,2590.3
wheat/winter wheat,1992-10-01,1993-08-01,3351.1
wheat/winter wheat,1993-10-01,1993-12-31,0
```

Everything that is not in the document has a default. In particular, the model parameters (`parameters`) are left out completely here: MONICA uses its general parameters (see [Left-out parameter sets](#left-out-parameter-sets-are-the-defaults)).

More examples come with every MONICA 4 release package (`projects/` in the zip) and are in MONICA's repository: [`examples/format2/projects`](https://github.com/zalf-rpm/monica/tree/main/examples/format2/projects) and [`docs/format2`](https://github.com/zalf-rpm/monica/tree/main/docs/format2) (`hohenfinow2.jsonc` is the complete MONICA 3 Hohenfinow2 example in format 2, with comments on every section).

______________________________________________________________________

## The sections

A document is a JSON object. `"format": "monica/2"` is required; it is how MONICA tells a format 2 document from a MONICA 3 `sim.json`. Everything else is optional.

| Section                  | Content                                                                                                                                       | Page                                                                                                                                                 |
| ------------------------ | --------------------------------------------------------------------------------------------------------------------------------------------- | ---------------------------------------------------------------------------------------------------------------------------------------------------- |
| `format`                 | `"monica/2"`                                                                                                                                  |                                                                                                                                                      |
| `include_base_path`      | where parameter set includes are read from, default `"${MONICA_PARAMETERS}/"`                                                                 | [below](#including-files)                                                                                                                            |
| `run`                    | `start`, `end` (dates)                                                                                                                        | [Run and climate](https://zalf-rpm.github.io/monica-documentation/latest/user_guide/configuration/run_and_climate/index.md)                          |
| `climate`                | the climate files and how to read them                                                                                                        | [Run and climate](https://zalf-rpm.github.io/monica-documentation/latest/user_guide/configuration/run_and_climate/index.md)                          |
| `site`                   | latitude, elevation, the soil layers, the soil profile, groundwater                                                                           | [Site and soil](https://zalf-rpm.github.io/monica-documentation/latest/user_guide/configuration/site_and_soil/index.md)                              |
| `parameters`             | the model's parameter sets: `simulation`, `crop_module`, `environment`, `soil_moisture`, `soil_organic`, `soil_temperature`, `soil_transport` | [Model parameters](https://zalf-rpm.github.io/monica-documentation/latest/user_guide/configuration/parameters/index.md)                              |
| `library`                | crops, mineral and organic fertilizers by id; your own output names                                                                           | [Library, rotations and worksteps](https://zalf-rpm.github.io/monica-documentation/latest/user_guide/configuration/rotations_and_worksteps/index.md) |
| `rotation` / `rotations` | the management: cultivation methods and their worksteps                                                                                       | [Library, rotations and worksteps](https://zalf-rpm.github.io/monica-documentation/latest/user_guide/configuration/rotations_and_worksteps/index.md) |
| `modules`                | other models for soil temperature or evapotranspiration (Crop2ML, experimental)                                                               | [Modules](https://zalf-rpm.github.io/monica-documentation/latest/user_guide/configuration/modules/index.md)                                          |
| `output`                 | what to write, when, and where                                                                                                                | [Outputs](https://zalf-rpm.github.io/monica-documentation/latest/user_guide/configuration/outputs/index.md)                                          |
| `custom_id`, `shared_id` | only for server requests                                                                                                                      | [MONICA servers](https://zalf-rpm.github.io/monica-documentation/latest/user_guide/advanced/monica_server/index.md)                                  |

The names are **snake_case** everywhere (`latitude`, `is_winter_crop`, `organic_carbon`), and they are the same names MONICA uses internally - also in the paths of the outputs. Values that are names stay as they are: workstep types (`"Sowing"`), output names (`"crop.yield"`, MONICA 3's `"Yield"`), climate elements (`"globrad"`), units. *Fertilizer* is spelled with a *z*, in format 2 (`mineral_fertilizers`) as in the directories of monica-parameters (`mineral-fertilizers/`). MONICA 3's directory names (`mineral-fertilisers/`, `organic-fertilisers/`) still work: MONICA 4 then reads the file of the new name, with a warning.

______________________________________________________________________

## Comments: `.jsonc` files

A file named `.jsonc` may contain comments (`// ...` and `/* ... */`) and trailing commas. A `.json` file must be strict JSON; a comment in it is an error that tells you to rename the file to `.jsonc`. This applies to all files MONICA reads: documents, included sections and included parameter files.

The `__key` comments of MONICA 3 files are no longer needed.

To read `.jsonc` files in Python, use for example `json5` (`pip install json5`, `json5.load(f)`).

______________________________________________________________________

## Including files

### A section from a file of its own

Every section except `format` and `include_base_path` can come from a file of its own. The file contains exactly what would otherwise stand in the document; its path is relative to the document:

```
"site": {"include": "site.jsonc"},
"library": {"include": "library.jsonc"}
```

with `site.jsonc`:

```
// the site, used by several documents
{
  "latitude": 52.8,
  "soil_profile": [
    {"thickness": [30, "cm"], "ka5_texture_class": "Sl2", "organic_carbon": [0.8, "%"], "raw_density": [1446, "kg m-3"]},
    {"thickness": [170, "cm"], "ka5_texture_class": "Sl2", "organic_carbon": [0.1, "%"], "raw_density": [1446, "kg m-3"]}
  ]
}
```

This way several simulations can share a site, a library of crops, or an output definition, and a simulation can still be kept in a single file when that is more convenient.

### A parameter set from a file

A *parameter set* - one of the sets in `parameters`, a crop's `species`, `cultivar` and `residue`, a fertilizer - can be given inline as an object, or read from a file:

```
"species": {"include": "crops/wheat.json"}
```

The path of a parameter set include is relative to `include_base_path`, which defaults to `"${MONICA_PARAMETERS}/"`: the [monica-parameters](https://github.com/zalf-rpm/monica-parameters) directory (see [below](#where-monica-finds-monica-parameters)). An absolute path is used as it is, and so is one that starts with an environment variable (`"${MY_PARAMETERS}/crops/wheat.json"`). `include_base_path` can name another directory, also with environment variables (`"${HOME}/my-parameters/"`); a relative one is relative to the document, as every other path in it.

### Changing values of an included set: `override`

`override` changes some values of an included set and keeps the rest:

```
"cultivar": {
  "include": "crops/wheat/winter-wheat.json",
  "override": {"begin_sensitive_phase_heat_stress": [600, "°C d"]}
}
```

```
"environment": {
  "include": "general/environment.json",
  "override": {"leaching_depth": [160, "cm"], "atmospheric_co2": 450}
}
```

This replaces MONICA 3's `"="` key. A key inside `override` replaces the value of the included file; for a nested parameter set (e.g. the `automatic_irrigation_parameters` of the simulation parameters), only the keys given are replaced.

The included files of monica-parameters may use the old MONICA 3 names (`"BeginSensitivePhaseHeatStress"`) or the format 2 names: MONICA reads both in included files without a warning. The names in `override` are format 2 names.

______________________________________________________________________

## Values and their units

A number is in the unit of the parameter it sets: `"leaching_depth": 1.6` means 1.6 m because `leaching_depth` is in m. The unit of each parameter is in the [Parameter Reference](https://zalf-rpm.github.io/monica-documentation/latest/parameters/format2_reference/index.md).

A value may also be written with a unit, `[value, "unit"]`. MONICA converts it into the parameter's unit if the units are compatible, and stops with an error if they are not:

```
"thickness": [30, "cm"],              // 0.3 m
"bulk_density": [1.5, "g cm-3"],      // 1500 kg m-3
"organic_carbon": [0.8, "%"],         // 0.008 kg kg-1
"amount": [80, "kgN ha-1"]            // a mineral fertilization
```

```
format 2: rotation[0].worksteps[1].amount: 'kg' doesn't fit 'kgN ha-1'
```

A few rules:

- **Shares are fractions** (0 to 1): `"min_asw": 0.2`, `"export_share": 0.85`, `"organic_carbon": 0.008`. Percent only with the unit: `[20, "%"]`. (Several MONICA 3 parameters were in percent; their format 2 names are fractions.)
- Each value is also checked against the parameter's type: a number, a whole number, `true`/`false`, a text, a date `"YYYY-MM-DD"`, or a list of these.
- Where the reference marks a unit as a *guess*, the unit was not documented in MONICA's code; only that unit is accepted, it isn't converted.

The units follow the usual SI spellings: `m`, `cm`, `mm`, `kg m-3`, `kgN ha-1`, `°C`, `°C d`, `d-1`, `mg L-1`, `%`. A `/` may replace a negative exponent (`"g/cm3"` is `"g cm-3"`, `"J/cm2"` is `"J cm-2"`). Units are case-sensitive (`"G CM-3"` is an error).

______________________________________________________________________

## Unknown keys, `x-` keys and old names

- **An unknown key is an error** that names the key and the closest known one:

```
format 2: site: unknown key 'latitud' - did you mean 'latitude'?
```

A misspelled parameter therefore no longer silently keeps its default.

- **Keys starting with `x-` are ignored** everywhere, at any level. Use them for your own data (notes, values for your scripts, alternatives you want to keep in the file):

```
"site": {"latitude": 52.8, "x-source": "field book 2019, plot 4"}
```

`"$schema"` is ignored as well (it is for editors, see [below](#editor-support-json-schema)).

- **Old names are read, with a warning.** MONICA 3 names (`"Latitude"`, `"csv-separator"`, `"fertiliser"`, ...) and earlier format 2 names still work:

```
format 2: site: 'Latitude' is the old name of 'latitude'
```

The [Parameter Reference](https://zalf-rpm.github.io/monica-documentation/latest/parameters/format2_reference/index.md) lists the old names of every parameter. `monica-run convert` writes a document with the new names.

______________________________________________________________________

## Left-out parameter sets are the defaults

Every parameter has a default, and a parameter set that a document leaves out of `parameters` is MONICA's default set. **The defaults are MONICA's general parameters**, the values of `general/*.json` in monica-parameters (`crop.json`, `environment.json`, `soil-moisture.json`, `soil-organic.json`, `soil-temperature.json`, `soil-transport.json`). Nothing is read for a left-out set, so

```
"parameters": {}
```

and

```
"parameters": {
  "crop_module": {"include": "general/crop.json"},
  "environment": {"include": "general/environment.json"},
  "soil_moisture": {"include": "general/soil-moisture.json"},
  "soil_organic": {"include": "general/soil-organic.json"},
  "soil_temperature": {"include": "general/soil-temperature.json"},
  "soil_transport": {"include": "general/soil-transport.json"}
}
```

give the same results. A set that is given contains only the values that differ: `"soil_moisture": {"use_texture_kr": true}` changes one switch and keeps every other soil moisture parameter at its default.

Different from MONICA 3

MONICA 3 used built-in values for a set that was missing in `site.json` or `crop.json`, and these were mostly zero (crops did not grow). MONICA 4 uses the general parameters, also when it runs MONICA 3 files.

______________________________________________________________________

## Where MONICA finds monica-parameters

The crops, crop residues and fertilizers are usually included from [monica-parameters](https://github.com/zalf-rpm/monica-parameters). MONICA looks for it

1. in the environment variable `MONICA_PARAMETERS`, if it is set;
1. otherwise in a directory `monica-parameters` next to the directory of the `monica-run` binary (the release packages have `bin/` and `monica-parameters/` side by side), then in the binary's directory.

```
export MONICA_PARAMETERS=$HOME/monica-parameters
```

```
set MONICA_PARAMETERS=C:\monica\monica-parameters
```

The release packages contain the branch `format2` of monica-parameters, whose files use the format 2 names. MONICA reads the `master` branch (MONICA 3 names) as well.

MONICA itself needs nothing from monica-parameters: the general parameters are its defaults, and the three soil tables (`soil/CapillaryRiseRates.json`, `soil/SoilCharacteristicData.json`, `soil/SoilCharacteristicModifier.json`) are built into the program. A file of the same name in `${MONICA_PARAMETERS}/soil/` replaces the built-in table. Only what a document includes is read from monica-parameters.

______________________________________________________________________

## Editor support: JSON Schema

MONICA can describe format 2 as a [JSON Schema](https://json-schema.org/):

```
monica-run schema monica-format2.schema.json
```

The release packages contain it as `documentation/monica-format2.schema.json`. With the schema, editors such as VS Code offer completion of every key, show each parameter's unit and description, and mark errors while you type. Point a document at the schema with a `"$schema"` key (the path is relative to the document):

```
{
  "$schema": "../../documentation/monica-format2.schema.json",
  "format": "monica/2",
  ...
}
```

or map `*.jsonc` files to the schema in the editor's settings (VS Code: `json.schemas`).

______________________________________________________________________

## Seeing what MONICA runs: `resolve`

```
monica-run resolve sim.jsonc resolved.jsonc
```

writes the document MONICA actually runs, and runs nothing: every include read, every `override` applied, library ids replaced by their entries, the defaults of the output filled in, the old names renamed, the values in MONICA's units. It has the same structure as the document and the climate files' absolute paths, so it can be run from any directory (`monica-run resolved.jsonc`) and edited by scripts. See [Converting from MONICA 3](https://zalf-rpm.github.io/monica-documentation/latest/user_guide/configuration/converting_from_monica_3/#the-resolved-document-resolve).

______________________________________________________________________

## The complete list of names

Every section, every parameter set and every key - with its value type, its unit and its old names - is listed in the [format 2 reference](https://zalf-rpm.github.io/monica-documentation/latest/parameters/format2_reference/index.md). MONICA writes the same list with `monica-run reference reference.md`; the release packages contain it as `documentation/reference.md`.
