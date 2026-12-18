# Release packages (Windows, Linux)

MONICA 4 is distributed as a ZIP archive for **Windows** (x64) and for **Linux** (x86-64). There is nothing to install: unpack the archive and run the programs in its `bin/` folder. You can keep several versions side by side, for example one per project.

MONICA 3

The Windows ZIP packages of MONICA 3 (3.6.12 to 3.7.x) and their `run_monica.cmd` scripts are described in the [MONICA 3 documentation](https://zalf-rpm.github.io/monica-documentation/3.7/user_guide/installation/windows_installation/).

______________________________________________________________________

## 1. Requirements

| Platform | Requirement                                                                                                                                          |
| -------- | ---------------------------------------------------------------------------------------------------------------------------------------------------- |
| Windows  | Windows 10 or newer, 64 bit (x64)                                                                                                                    |
| Linux    | x86-64 with glibc 2.28 or newer: Debian 10, Ubuntu 18.10, RHEL/Rocky/Alma Linux 8, Fedora 29, openSUSE Leap 15.1 and newer. Not Alpine Linux (musl). |
| CPU      | an x86-64 processor with FMA instructions (Intel Haswell, AMD Piledriver or newer, i.e. from about 2013 on)                                          |

The programs are single, self-contained executables. On Linux they need nothing but the C library (glibc); ZeroMQ and Cap'n Proto are linked in. Python is only needed for the [producer-consumer example](https://zalf-rpm.github.io/monica-documentation/latest/user_guide/how_to_run/python_producer_consumer/index.md).

______________________________________________________________________

## 2. Download

Download the package for your platform from the [MONICA releases page](https://github.com/zalf-rpm/monica/releases):

| File                                                                  | Contents                                                   |
| --------------------------------------------------------------------- | ---------------------------------------------------------- |
| `monica_win64_<version>.zip`                                          | the Windows package                                        |
| `monica_linux-x64_<version>.zip`                                      | the Linux package                                          |
| `monica-run_<platform>_<version>[.exe]`, `monica-zmq-server_...`, ... | the programs on their own, without parameters and examples |

The single programs are useful on a server or an HPC cluster, where you only need `monica-run` or `monica-zmq-server` and bring your own parameters.

______________________________________________________________________

## 3. Unpack

Unpack the ZIP file, for example to `C:\monica`. Windows Explorer's *Extract All...* is enough.

```
unzip monica_linux-x64_<version>.zip -d ~/monica
```

The ZIP keeps the programs' executable permission. If you unpacked it with a tool that drops it, restore it with `chmod +x ~/monica/monica_linux-x64_<version>/bin/*`.

The unpacked folder looks like this:

```
monica_<platform>_<version>/
├── bin/                   the programs
│   ├── monica-run
│   ├── monica-zmq-server
│   ├── monica-zmq-proxy
│   ├── monica-capnp-server
│   ├── monica-capnp-fbp-component
│   └── LICENSE
├── monica-parameters/     crops, crop residues, fertilizers, general parameters, soil tables
├── projects/              examples, each with a README
├── documentation/         the format 2 reference, its JSON Schema, how-to-use.md
└── README.md
```

| Program                      | What it does                                                                                                                                                               |
| ---------------------------- | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `monica-run`                 | runs a simulation from a file: `monica-run sim.jsonc` ([command line](https://zalf-rpm.github.io/monica-documentation/latest/user_guide/how_to_run/command_line/index.md)) |
| `monica-zmq-server`          | MONICA as a ZeroMQ server: requests in, results out ([MONICA servers](https://zalf-rpm.github.io/monica-documentation/latest/user_guide/advanced/monica_server/index.md))  |
| `monica-zmq-proxy`           | spreads requests over several ZeroMQ servers                                                                                                                               |
| `monica-capnp-server`        | MONICA as a Cap'n Proto service                                                                                                                                            |
| `monica-capnp-fbp-component` | MONICA as a component of a flow-based (FBP) pipeline                                                                                                                       |

______________________________________________________________________

## 4. Run the examples

Each example in `projects/` has a README. Run them from their folder:

```
cd C:\monica\monica_win64_<version>\projects\Hohenfinow2-single-run
..\..\bin\monica-run.exe hohenfinow2.jsonc
```

```
cd ~/monica/monica_linux-x64_<version>/projects/Hohenfinow2-single-run
../../bin/monica-run hohenfinow2.jsonc
```

The run takes well under a second and writes `sim-out.csv` next to `hohenfinow2.jsonc`: the daily values, monthly and yearly sums, the crops' yields and the state on each 31 March. Open it in a spreadsheet program or a text editor.

| Example                         | What it shows                                                                                                                                                                                                                                      |
| ------------------------------- | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `Hohenfinow2-single-run`        | seven years (1991-1997) of a crop rotation at Hohenfinow (Brandenburg, Germany): winter rye, silage maize, potato, winter wheat, winter barley, spring barley, winter rape, on a sandy soil - everything in one format 2 file, `hohenfinow2.jsonc` |
| `Hohenfinow2-format2-features`  | sections from files of their own, rotations with their own time ranges, automatic sowing and harvest, a climate scenario calculated while the weather is read, a calibrated cultivar, converting the MONICA 3 files                                |
| `Hohenfinow2-producer-consumer` | Python scripts that send requests to a MONICA server and collect the results ([producer-consumer pipeline](https://zalf-rpm.github.io/monica-documentation/latest/user_guide/how_to_run/python_producer_consumer/index.md))                        |

To see what MONICA actually runs - every included file read, every value in MONICA's units - write the *resolved* document:

```
../../bin/monica-run resolve hohenfinow2.jsonc resolved.jsonc
```

______________________________________________________________________

## 5. Where MONICA finds its parameters

A format 2 document includes parameter sets from the parameter directory, for example `{"include": "crops/wheat.json"}`. MONICA finds that directory

1. in the environment variable `MONICA_PARAMETERS`, if it is set,
1. otherwise as `monica-parameters/` next to the folder the program is in (in the package: `bin/` and `monica-parameters/` side by side),
1. otherwise as `monica-parameters/` in the program's folder.

So the programs of an unpacked package find the package's parameters by themselves. To use another copy, for example a clone of the [monica-parameters repository](https://github.com/zalf-rpm/monica-parameters) with your own crops, set `MONICA_PARAMETERS`:

```
set MONICA_PARAMETERS=C:\path\to\monica-parameters
```

```
$env:MONICA_PARAMETERS = "C:\path\to\monica-parameters"
```

```
export MONICA_PARAMETERS=/path/to/monica-parameters
```

The package contains the parameters in format 2 names (the `format2` branch of monica-parameters). MONICA 4 also reads the MONICA 3 names of the `master` branch, so both work.

Note

MONICA itself needs nothing from the parameter directory: MONICA's general parameters are its defaults, and the three soil tables (`soil/CapillaryRiseRates.json`, `SoilCharacteristicData.json`, `SoilCharacteristicModifier.json`) are built into the programs. Only what a document includes - crops, crop residues, fertilizers - is read from it. A file in `${MONICA_PARAMETERS}/soil/` with the name of a soil table is read instead of the built-in one.

______________________________________________________________________

## 6. Use MONICA from anywhere (optional)

To run `monica-run` without its path, add the `bin` folder to `PATH`:

Open *Settings → System → About → Advanced system settings → Environment Variables*, select `Path` under *User variables*, choose *Edit* and add the `bin` folder, e.g. `C:\monica\monica_win64_<version>\bin`. Open a new command prompt afterwards and check:

```
monica-run.exe --version
```

Add to `~/.bashrc` (or your shell's start file):

```
export PATH="$HOME/monica/monica_linux-x64_<version>/bin:$PATH"
```

and check in a new shell:

```
monica-run --version
```

When `monica-run` runs from `PATH`, it still finds the package's `monica-parameters/` next to its `bin/` folder.

______________________________________________________________________

## 7. Updating

Unpack the new version into a folder of its own and keep the old one as long as projects use it. A project's results belong to the MONICA version, the parameters and the input data together - record all three (see [MONICA Versions](https://zalf-rpm.github.io/monica-documentation/latest/user_guide/versions/index.md)).

Windows SmartScreen

The programs aren't signed. The first time you run one, Windows may show *"Windows protected your PC"*. Choose *More info → Run anyway* if the file comes from the MONICA releases page.
