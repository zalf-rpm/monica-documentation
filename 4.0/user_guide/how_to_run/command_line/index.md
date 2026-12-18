# Running MONICA from the Command Line

`monica-run` runs a simulation from a file and writes its results. It is the program most users need; the others run MONICA as a service ([MONICA servers](https://zalf-rpm.github.io/monica-documentation/latest/user_guide/advanced/monica_server/index.md)).

______________________________________________________________________

## 1. MONICA's programs

| Program                      | Purpose                                                                                                                                                                                                                     |
| ---------------------------- | --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `monica-run`                 | runs a simulation from a format 2 document, from MONICA 3's `sim.json` (with its `crop.json` and `site.json`) or from a saved server request                                                                                |
| `monica-zmq-server`          | MONICA as a ZeroMQ server                                                                                                                                                                                                   |
| `monica-zmq-proxy`           | distributes requests over several ZeroMQ servers                                                                                                                                                                            |
| `monica-capnp-server`        | MONICA as a Cap'n Proto service                                                                                                                                                                                             |
| `monica-capnp-fbp-component` | MONICA as a component of a flow-based (FBP) pipeline                                                                                                                                                                        |
| `monica-module`              | runs a swappable model module (soil temperature, evapotranspiration) on its own (experimental) - only in a [source build](https://zalf-rpm.github.io/monica-documentation/latest/user_guide/installation/building/index.md) |

In a [release package](https://zalf-rpm.github.io/monica-documentation/latest/user_guide/installation/release_packages/index.md) they are in `bin/`. On Windows the programs end in `.exe`; in PowerShell a program in the current folder needs a leading `.\` (`.\monica-run.exe`).

______________________________________________________________________

## 2. Running a simulation

A format 2 document (`"format": "monica/2"`) contains the whole simulation - climate, site and soil, parameters, crop rotation, outputs - or includes parts of it from other files ([Configuration](https://zalf-rpm.github.io/monica-documentation/latest/user_guide/configuration/overview/index.md)):

```
cd projects/Hohenfinow2-single-run
../../bin/monica-run hohenfinow2.jsonc
```

```
cd projects\Hohenfinow2-single-run
..\..\bin\monica-run.exe hohenfinow2.jsonc
```

```
cd projects\Hohenfinow2-single-run
..\..\bin\monica-run.exe hohenfinow2.jsonc
```

Paths in a document - the climate files, the output file, included files - are relative to the document, so it runs from any folder. Included parameter sets (`{"include": "crops/wheat.json"}`) are found in the parameter directory: `MONICA_PARAMETERS`, or the package's `monica-parameters/` ([where MONICA finds its parameters](https://zalf-rpm.github.io/monica-documentation/latest/user_guide/installation/release_packages/#5-where-monica-finds-its-parameters)).

### MONICA 3 files

`monica-run` still runs MONICA 3's three files. Give it the `sim.json`; the paths of `crop.json`, `site.json` and the climate file are taken from it, relative to its folder:

```
monica-run sim.json
```

MONICA converts them to a format 2 document first and runs that, with the same results as MONICA 3. To move to format 2 for good, convert them once with `monica-run convert` ([below](#4-commands-converting-and-inspecting)). A server request saved as a file (`"type": "Env"`) runs the same way.

### Files with comments: `.jsonc`

A file named `.jsonc` may contain comments (`// ...`, `/* ... */`) and trailing commas. A `.json` file must be strict JSON; a comment in it is an error that says to rename the file to `.jsonc`.

______________________________________________________________________

## 3. Where the results go

The document's `output` section says what is written and where ([Outputs](https://zalf-rpm.github.io/monica-documentation/latest/user_guide/configuration/outputs/index.md)):

```
"output": {
  "write_file": true,
  "file": "sim-out.csv",          // relative to the document
  "file_per_event": false,         // true: a file per event, sim-out_daily.csv, sim-out_crop.csv, ...
  "events": [ ... ]
}
```

- With `"write_file": true`, the results go to `output.file`.
- Without a file they go to the console (standard output), so they can be redirected: `monica-run sim.jsonc > results.csv`.
- `-o FILE` writes to `FILE` instead, relative to the current folder.
- An event with a `"file"` of its own always goes there.

Messages - errors and warnings - go to standard error, so they never end up in the results.

______________________________________________________________________

## 4. Commands: converting and inspecting

Besides running a simulation, `monica-run` has five commands. Each reads its input first and writes its output second, and runs no simulation:

| Command                                        | Does                                                                                                                                                                                                                        |
| ---------------------------------------------- | --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `monica-run convert sim.json new.jsonc`        | converts `sim.json` with its `crop.json` and `site.json` into one format 2 document, `new.jsonc`. The new document gives the same results.                                                                                  |
| `monica-run resolve doc.jsonc resolved.jsonc`  | writes the document MONICA actually runs: every include read, every `override` applied, library ids replaced, old names renamed, all values in MONICA's units. Works for format 2 documents, `sim.json` and saved requests. |
| `monica-run schema monica-format2.schema.json` | writes the JSON Schema of format 2, for editors (completion, units, checks while typing)                                                                                                                                    |
| `monica-run reference reference.md`            | writes the reference of every format 2 parameter, its value, unit and old names (Markdown)                                                                                                                                  |
| `monica-run convert-parameters DIR`            | converts the parameter files in `DIR` (crops, crop residues, fertilizers, general; e.g. a copy of monica-parameters) to format 2 names, in place                                                                            |

`convert` keeps the old files' explanations (`"__..."` keys) as comments and warns about every value whose meaning needed a guess. `resolve` is the best way to check what a document really means: the output is a complete, self-contained format 2 document that can be run again (with the climate files as absolute paths, so from any folder), compared or changed by a script.

```
monica-run convert old-format/sim.json hohenfinow2.jsonc
monica-run hohenfinow2.jsonc
monica-run resolve hohenfinow2.jsonc check.jsonc
```

______________________________________________________________________

## 5. Options

```
monica-run [--log LEVEL] [-o FILE] DOCUMENT
monica-run COMMAND ...
```

| Option            | Description                                                                                                                                                                                                        |
| ----------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ |
| `-o FILE`         | write the results to `FILE` (relative to the current folder) instead of the document's `output.file`                                                                                                               |
| `--log LEVEL`     | what MONICA says on standard error: `debug`, `info`, `warning` (the default) or `error`. `--log debug` adds what a run does: the files included, the climate data, the simulated period and every workstep applied |
| `-h`, `--help`    | show the options and commands                                                                                                                                                                                      |
| `-v`, `--version` | show the version                                                                                                                                                                                                   |

Without any argument, `monica-run` shows the options. Warnings are always shown.

Everything about the simulation is in the document. MONICA 3's options that changed it are gone; using one is an error that names its replacement:

| MONICA 3 option                                                                   | In MONICA 4                                                                                              |
| --------------------------------------------------------------------------------- | -------------------------------------------------------------------------------------------------------- |
| `-sd`, `-ed` (`--start-date`, `--end-date`)                                       | `run.start`, `run.end` in the document                                                                   |
| `-w` (`--path-to-climate`)                                                        | `climate.files` in the document                                                                          |
| `-c`, `-s` (`--path-to-crop`, `--path-to-site`)                                   | the `crop.json` and `site.json` that `sim.json` names (or the format 2 document's `rotation` and `site`) |
| `-m` (`--write-multiple-output-files`)                                            | `"file_per_event": true` in the `output` section                                                         |
| `-op` (`--path-to-output`)                                                        | the folder is part of `output.file`, or `-o FILE`                                                        |
| `-d` (`--debug`)                                                                  | `--log debug`                                                                                            |
| `-r`/`--resolved`, `--convert`, `--schema`, `--reference`, `--convert-parameters` | the commands above (note: input first, output second)                                                    |

### Examples

Write the results to another file:

```
monica-run -o results/run1.csv hohenfinow2.jsonc
```

See what MONICA does, day by day:

```
monica-run --log debug hohenfinow2.jsonc
```

Run only 1995, or with another weather file: change `run` or `climate.files` in a copy of the document - by hand or with a script. A script that writes one document per scenario is the usual way to run many variants:

```
import json, json5, subprocess  # pip install json5 (reads .jsonc)
doc = json5.load(open("hohenfinow2.jsonc"))
doc["run"] = {"start": "1995-01-01", "end": "1995-12-31"}
doc["climate"]["files"] = "climate-warmer.csv"
doc["output"]["file"] = "warmer.csv"
json.dump(doc, open("warmer.json", "w"), indent=2)   # in the same folder: the relative paths stay valid
subprocess.run(["monica-run", "warmer.json"], check=True)
```

______________________________________________________________________

## 6. Messages and exit codes

`monica-run` exits with **0** when the simulation ran and its results were written, and with **1** after an error. Errors name where the problem is:

```
Error parsing JSON (sim.json:2:26): a trailing comma isn't JSON - a .json file is strict JSON (comments, trailing commas and the like: name it .jsonc)
format 2: site: unknown key 'latitud' - did you mean 'latitude'?
format 2: library.crops.WW.species: couldn't include '/path/to/monica-parameters/crops/wheet.json'
```

Warnings don't stop the run:

```
format 2: parameters.simulation: 'frost_kill_on' is the old name of 'use_frost_kill'
Climate data warning: tmin > tmax on 2 day(s), the first on 1991-10-28 - check the column mapping and units.
```

More about errors: [Troubleshooting](https://zalf-rpm.github.io/monica-documentation/latest/user_guide/troubleshooting/troubleshooting_installation/index.md).

______________________________________________________________________

## 7. Environment variables

| Variable                  | Meaning                                                                                                                                                                                            |
| ------------------------- | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `MONICA_PARAMETERS`       | the parameter directory (`${MONICA_PARAMETERS}` in a document is replaced by it). Without it, MONICA uses `monica-parameters/` next to its `bin/` folder.                                          |
| `MONICA_MODULE_PLUGINS`   | plugin libraries with additional model modules (experimental), separated like `PATH` ([Modules](https://zalf-rpm.github.io/monica-documentation/latest/user_guide/configuration/modules/index.md)) |
| `MONICA_CAPNP_SCHEMA_DIR` | Cap'n Proto schemas to use instead of the built-in ones (only needed for special setups)                                                                                                           |

Any `${NAME}` in a path of a document is replaced by the environment variable `NAME`.

______________________________________________________________________

## 8. Modules on their own: `monica-module`

Experimental

Like the [modules](https://zalf-rpm.github.io/monica-documentation/latest/user_guide/configuration/modules/index.md) themselves, `monica-module` is experimental and may still change.

`monica-module`, built from source, runs one of MONICA's swappable modules (soil temperature, evapotranspiration) without MONICA, on inputs from a file - for example to compare a Crop2ML model with its reference implementation:

```
monica-module run soil_temperature Monica_SoilTemp input.json out.csv
monica-module run evapotranspiration Monica_Evapotranspiration input.json out.csv
monica-module from-sim sim.json input.json       # the soil temperature input from a MONICA 3 sim.json
```

`monica-module` without arguments lists the modules it knows. More in [Modules](https://zalf-rpm.github.io/monica-documentation/latest/user_guide/configuration/modules/index.md).

______________________________________________________________________

## 9. Converting HERMES files

The Python converter `monica-ini-to-json`, which turns a HERMES `monica.ini` with its weather files into MONICA 3 files, is part of MONICA 3 ([MONICA 3 documentation](https://zalf-rpm.github.io/monica-documentation/3.7/user_guide/how_to_run/command_line/#8-converting-hermes-configuration-to-monica-json)). Its result runs with MONICA 4 as it is, and `monica-run convert` turns it into a format 2 document.
