# What's new in MONICA 4

MONICA 4 is a re-implementation of MONICA in the [Odin](https://odin-lang.org) programming language. The model is the same: with the same input, MONICA 4 gives the same results as MONICA 3 (with the usual 10 cm soil layers; see [Model changes](#model-changes)), which is checked automatically for every change against MONICA 3's test simulations. What is new is mostly around the model - how a simulation is described, what can be written out, and how MONICA is distributed.

Still using MONICA 3?

The documentation of MONICA 3 (the C++ versions up to 3.7.x) stays available: **[MONICA 3 documentation](https://zalf-rpm.github.io/monica-documentation/3.7/)**. MONICA 4 still reads MONICA 3's input files, so you can switch first and convert later.

## A new input format: format 2

A simulation is **one file** (`"format": "monica/2"`) instead of `sim.json`, `crop.json` and `site.json`:

```
{
  "format": "monica/2",
  "run": {"start": "1991-01-01", "end": "1997-12-31"},
  "climate": {"files": "climate.csv"},
  "site": {"latitude": 52.8, "soil_profile": [ ... ]},
  "library": {"crops": {"WR": {"include": "crops/rye/winter-rye.json"}}},
  "rotation": [ ... ],
  "output": {"file": "sim-out.csv", "events": [ ... ]}
}
```

- **Clear, consistent names** in snake_case, e.g. `begin_sensitive_phase_heat_stress` instead of `BeginSensitivePhaseHeatStress`. Switches that turn a process on or off start with `use_` (`use_frost_kill`, `use_nitrogen_response`). The [format 2 reference](https://zalf-rpm.github.io/monica-documentation/latest/parameters/format2_reference/index.md) lists every name with its MONICA 3 name; the old names are still read, with a warning.
- **Values with units.** A number is in the parameter's unit; `[30, "cm"]`, `[1.4, "g cm-3"]` or `[80, "%"]` give another one, which MONICA converts. A value in a unit that doesn't fit is an error. Shares are always fractions (0-1).
- **Checked input.** Every value is checked against its parameter (type and unit), an unknown key is an error that names the closest known one, and a key twice in an object is an error. Keys starting with `x-` are left alone, for your own scripts.
- **Comments** in `.jsonc` files: `// ...` and `/* ... */`, and trailing commas.
- **Files of their own.** Any section can come from another file, `{"include": "site.jsonc"}`, so several simulations can share a site, a crop library or the outputs. `override` changes single values of an included set.
- **A library** of crops and fertilizers by id, used by the worksteps.
- **Several rotations with their own time ranges** (`rotations`).
- **Left-out parameter sets are MONICA's defaults**, which are exactly its general parameters (`monica-parameters/general/*.json`) - nothing has to be included for them. The soil tables MONICA needs are built in as well.
- **Editor support**: a JSON Schema (`monica-run schema`) gives completion, the unit of every parameter, and the checks while typing, e.g. in VS Code.
- **Converting**: `monica-run convert sim.json new.jsonc` turns MONICA 3 input into one format 2 file that gives the same results; `monica-run resolve` writes what MONICA actually runs, with every include read and every value in MONICA's units.
- **A simpler command line**: `monica-run DOCUMENT` runs a simulation, with `-o FILE` and `--log LEVEL` as its only options; `convert`, `resolve`, `schema`, `reference` and `convert-parameters` are commands. Everything about the simulation is in the document: MONICA 3's `-sd`, `-ed`, `-w`, `-c`, `-s`, `-m`, `-op` and `-d` are gone, and using one is an error that names what replaces it ([command line](https://zalf-rpm.github.io/monica-documentation/latest/user_guide/how_to_run/command_line/#5-options)).

See [Configuration (format 2)](https://zalf-rpm.github.io/monica-documentation/latest/user_guide/configuration/overview/index.md) and [Converting from MONICA 3](https://zalf-rpm.github.io/monica-documentation/latest/user_guide/configuration/converting_from_monica_3/index.md).

## Climate data

- Columns are mapped to MONICA's elements **with their units** (`"globrad": {"from": "Rs", "unit": "J/cm2"}`), which MONICA converts; a units line in the file can be used, too.
- **Calculations while reading**: `calc` on a column, and new columns that the file doesn't have (a constant CO2, or a scenario such as "2 °C warmer and 10 % more rain").
- **Several files merged**, e.g. measured weather completed by another source.
- Missing values (`NA`, `-9999`, ...), day-of-year columns, whitespace-separated files and decimal commas.
- Clear errors (line, column and value) and warnings about implausible values.

See [Run and climate](https://zalf-rpm.github.io/monica-documentation/latest/user_guide/configuration/run_and_climate/index.md).

## Outputs

- **Any value by its path** in the model, e.g. `soil_column.layers.temperature`, with its unit, and with a `calc` (e.g. the difference of two values).
- **Readable output names**: `crop.lai`, `crop.yield`, `water.et_actual`, `soil.moisture`, ... MONICA 3's names (`LAI`, `Yield`, `Act_ET`, `Mois`) are a set a document switches on, `"library": {"outputs": {"include": "monica:monica3"}}`; converted MONICA 3 files have it. The stresses (`crop.water_stress`, ...) are 0 = no stress, the opposite of MONICA 3's factors. See [Outputs](https://zalf-rpm.github.io/monica-documentation/latest/user_guide/configuration/outputs/#output-names).
- **ICASA codes** for AgMIP and AMEI exercises (`LAID`, `CWAD`, `CWAM`, ...): `{"include": "monica:icasa"}`, see [ICASA output codes](https://zalf-rpm.github.io/monica-documentation/latest/user_guide/configuration/output_names_icasa/index.md).
- **Your own output names** in `library.outputs`, e.g. `"yield_t": {"path": "crop.yield", "calc": ["/", 1000], "unit": "t ha-1"}`, also from a file of your own (`{"include": "my-outputs.jsonc"}`).
- **Derived values** (`derived.crop.primary_yield`, `derived.soil.organic_carbon`, ...), **organs by name** (`current_crop_module.organ_biomass.leaf`), a **conditional step** in `calc` (`["?", then, else]`) and **missing values** written as you choose (`"missing"`: 0, a number, `NaN`, empty).
- **Depth ranges** instead of layer numbers: `["soil.moisture", {"depth": [0, 0.3]}]` averages 0-30 cm whatever the layers are; `INT` integrates over the depth, `SUM`, `MIN`, `MAX` and others aggregate.
- **Shortcuts**: a whole output event by name, `"monica:water-balance"` (its columns close MONICA's water balance row by row), `"monica:crop-summary"`, `"monica:weather"`, `"monica:crop-daily"`, or a file of your own; see [Outputs](https://zalf-rpm.github.io/monica-documentation/latest/user_guide/configuration/outputs/#shortcuts-whole-events-by-name).
- **A file per event** (`"file"` on an event, or `file_per_event`), and rows as JSON objects for scripts.
- `crop.rooting_depth` (MONICA 3: `RootingDepth`) in m.

See [Outputs](https://zalf-rpm.github.io/monica-documentation/latest/user_guide/configuration/outputs/index.md).

## Exchangeable process modules (Crop2ML, experimental)

Experimental

The modules are experimental: not yet stable and not ready for production use. Their configuration (the `modules` section, the plugin libraries, `monica-module`) may still change, and which modules come with a release is not decided yet.

Soil temperature and evapotranspiration can be computed by other models in the [Crop2ML](https://crop2ml.org) format, e.g. from the AMEI model intercomparison: **integrated** (instead of MONICA's own code), as **drivers** (alongside, for comparison, without changing MONICA's results), or **standalone** without MONICA. Modules can also come from plugin libraries. See [Modules (Crop2ML)](https://zalf-rpm.github.io/monica-documentation/latest/user_guide/configuration/modules/index.md).

## Saving and continuing a run

A run can save its state - at its end, or as snapshots during it on dates, every year's end or at events such as each harvest (`save.at`, or the `SaveState` workstep, MONICA 3's `SaveMonicaState`) - the model and the run around it (where the crop rotation is, what the worksteps have recorded, the outputs not finished yet) - and another run continues it the day after exactly as one run straight through, on any day, also mid-season. Or it starts from the model only with another crop rotation (`load.model_only`, e.g. after a spin-up). The state is JSON, gzipped with a path ending in `.gz` (about 7 times smaller); MONICA 3's Cap'n Proto states can't be loaded. See [Simulation parameters](https://zalf-rpm.github.io/monica-documentation/latest/parameters/general_parameters/simulation_parameters/#saving-and-loading-the-model-state).

## Release packages for Windows and Linux

MONICA 4 comes as **single executables** without further dependencies: unpack and run, on Windows (x64) and on Linux (x86-64, any distribution with glibc 2.28 or newer). The packages contain the examples in format 2 and the parameters. See [Release packages](https://zalf-rpm.github.io/monica-documentation/latest/user_guide/installation/release_packages/index.md).

## Servers

The ZeroMQ and Cap'n Proto servers take format 2 requests. Parameter sets that are the same in every request can be sent by their hash, and climate and soil data can come from Cap'n Proto services. MONICA 3 requests still work. See [MONICA servers](https://zalf-rpm.github.io/monica-documentation/latest/user_guide/advanced/monica_server/index.md).

## Model changes

In MONICA 4 and in MONICA 3.7.x alike (both give the same results):

- **Water uptake**: the deficit of the water uptake is taken from the deepest 10 cm of the root zone (before: the deepest layer), and there is no water stress when the groundwater is at most 10 cm below the roots (before: one layer).
- **Bare-soil evaporation (FAO-56 dual Kc)**: the readily evaporable water by KA5 texture class was never used because of a case mismatch; fixed.

Only in MONICA 4:

- **Depths instead of layer numbers.** Rules that were tied to a layer index now use the depth they mean - the evaporation depth, the capillary rise, the oxygen deficiency's 30 cm, the topsoil of the Van Genuchten-Tóth method, the infiltration depth. With the usual 10 cm layers the results are the same as MONICA 3's; with other layer thicknesses MONICA 4 now does what the parameters say, so its results differ from MONICA 3's.
- **New switches, off by default** (results don't change unless you switch them on): `use_dual_kc_without_crop`, `use_texture_kr` (a texture-based evaporation reduction after Amazirh et al. 2021) and `use_hermes_reducer_with_dual_kc` in the soil moisture parameters. See [Evaporation](https://zalf-rpm.github.io/monica-documentation/latest/model_science/soil_processes/evaporation/index.md).
