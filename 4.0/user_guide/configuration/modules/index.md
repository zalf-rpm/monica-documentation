# Modules (Crop2ML, experimental)

Experimental

The modules are experimental: not yet stable and not ready for production use. Their configuration (the `modules` section, the plugin libraries, `monica-module`) may still change, and which modules come with a release is not decided yet.

MONICA 4 can compute two of its processes with other models: **soil temperature** and **evapotranspiration**. These models are [Crop2ML](https://crop2ml.org) packages, most of them from the [AMEI](https://github.com/AgriculturalModelExchangeInitiative) model intercomparison, translated into MONICA's language.

Without a `modules` section nothing of this runs, and MONICA gives the same results as MONICA 3.

______________________________________________________________________

## Three ways to use a module

| Way            | What runs                                                                                                                   | For                                                              |
| -------------- | --------------------------------------------------------------------------------------------------------------------------- | ---------------------------------------------------------------- |
| **Integrated** | the module *instead of* MONICA's own code for the process; the rest of MONICA (crop, soil water, nitrogen) uses its results | MONICA with another soil temperature or evapotranspiration model |
| **Driver**     | MONICA as it is, plus modules *alongside* that get exactly the same inputs each day; their results are only reported        | comparing models under identical conditions                      |
| **Standalone** | one module without MONICA, on inputs from a file                                                                            | testing a module, model exercises                                |

Integrated and driver can be combined: one module integrated, others (even the same one) as drivers.

```
flowchart TB
    IN["the day's weather and MONICA's state"] --> CHOICE{"modules.soil_temperature.module"}
    CHOICE -->|"none or 'internal'"| OWN["MONICA's own code"]
    CHOICE -->|"a module (integrated)"| MOD["the module"]
    OWN --> STATE["MONICA's state"]
    MOD -->|"results written back"| STATE
    STATE --> REST["the rest of the day: soil moisture, crop, ... and the outputs"]
    IN -.->|"the same inputs"| D1["driver module A"]
    IN -.->|"the same inputs"| D2["driver module B"]
    D1 -.-> REP["reported only"]
    D2 -.-> REP
```

______________________________________________________________________

## Configuration

```
"modules": {
  "soil_temperature": {"module": "Monica_SoilTemp"},
  "soil_temperature_drivers": ["DSSAT_ST_standalone", "ApsimCampbell"],
  "evapotranspiration": {"module": "internal"},
  "evapotranspiration_drivers": ["Monica_Evapotranspiration"],
  "plugins": ["../plugins/amei"]
}
```

| Key                                                      | Description                                                                                   |
| -------------------------------------------------------- | --------------------------------------------------------------------------------------------- |
| `soil_temperature`, `evapotranspiration`                 | `{"module": "<name>"}`: the integrated module; `"internal"` (or nothing) is MONICA's own code |
| `soil_temperature_drivers`, `evapotranspiration_drivers` | the modules to run alongside, in this order                                                   |
| `plugins`                                                | plugin libraries to load the modules from (see [below](#modules-from-plugin-libraries))       |

A wrong name, a module that can't be integrated, or a module listed twice stops the run before it starts, with a message.

### Which module can do what

| Process            | Module                                                                                                                                                                                                                         | Integrated                                                 | Driver | Standalone |
| ------------------ | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ | ---------------------------------------------------------- | ------ | ---------- |
| soil temperature   | MONICA's own (`internal`)                                                                                                                                                                                                      | default                                                    | -      | yes        |
| soil temperature   | `Monica_SoilTemp`, `DSSAT_ST_standalone`, `DSSAT_EPICST_standalone`, `ApsimCampbell`, `BiomaSurfacePartonSoilSWATC`, `BiomaSurfaceSWATSoilSWATC`, `Simplace_Soil_Temperature`, `SQ_Soil_Temperature`, `Stics_soil_temperature` | yes                                                        | yes    | yes        |
| evapotranspiration | MONICA's own (`internal`)                                                                                                                                                                                                      | default                                                    | -      | -          |
| evapotranspiration | `Monica_Evapotranspiration`                                                                                                                                                                                                    | yes, not with `"evapotranspiration_method": "FAO-56-Dual"` | yes    | yes        |
| evapotranspiration | `Monica_AMEI_potential_Evapotranspiration` (only ET0 and potential ET)                                                                                                                                                         | no                                                         | yes    | yes        |
| evapotranspiration | `Monica_Reference_Evapotranspiration` (only ET0)                                                                                                                                                                               | no                                                         | yes    | yes        |

`Monica_SoilTemp` and `Monica_Evapotranspiration` are MONICA's own code as Crop2ML packages; integrated, they give MONICA's own results. They are built into MONICA. All the other modules are in the plugin library `amei`.

Note

The release packages contain the two built-in modules only; the `amei` plugin and `monica-module` are not in them yet. The Docker image has the `amei` plugin; `monica-module` has to be [built from source](https://zalf-rpm.github.io/monica-documentation/latest/user_guide/installation/building/index.md).

______________________________________________________________________

## Outputs of modules

The [outputs](https://zalf-rpm.github.io/monica-documentation/latest/user_guide/configuration/outputs/#any-model-value-by-its-path) can name a module's values by path:

| What                                             | Path                                                                                                                                                |
| ------------------------------------------------ | --------------------------------------------------------------------------------------------------------------------------------------------------- |
| MONICA's values (also with an integrated module) | e.g. `soil_column.layers.temperature`, `soil_moisture.reference_evapotranspiration`                                                                 |
| a driver's outputs                               | `modules.soil_temperature_drivers.<name>.output.layer_temperature`, `modules.evapotranspiration_drivers.<name>.output.reference_evapotranspiration` |
| the inputs a driver got                          | `modules.<process>_drivers.<name>.input.<field>` (daily ones under `input.daily.<field>`)                                                           |
| a driver's own internal state                    | e.g. `modules.soil_temperature_drivers.DSSAT_ST_standalone.module.Dssat_St.s.srftemp`                                                               |

```
"output": {"events": [{"event": "monthly", "columns": [
  "date.month", ["soil.temperature", 1],
  {"path": "modules.soil_temperature_drivers.DSSAT_ST_standalone.output.layer_temperature", "layers": 1, "name": "DSSAT_T1"},
  {"path": "modules.soil_temperature_drivers.ApsimCampbell.output.layer_temperature", "layers": 1, "name": "Campbell_T1"},
  {"path": "modules.evapotranspiration_drivers.Monica_Evapotranspiration.output.reference_evapotranspiration", "name": "ET0_module"},
  "water.et0"
]}]}
```

A `calc` gives the difference between two modules directly:

```
{"path": "modules.soil_temperature_drivers.DSSAT_ST_standalone.output.surface_temperature",
 "name": "DSSAT-Monica.Surf", "unit": "K",
 "calc": ["-", "modules.soil_temperature_drivers.Monica_SoilTemp.output.surface_temperature"]}
```

______________________________________________________________________

## Modules from plugin libraries

A module doesn't have to be compiled into MONICA: it can come from a shared library (`.so` on Linux, `.dll` on Windows) that MONICA loads at the start, and then works like a built-in one - integrated, as a driver, or standalone - with the same results. The AMEI modules are such a library.

Name the libraries in `modules.plugins`, or in the environment variable `MONICA_MODULE_PLUGINS` (several separated as in `PATH`), which applies to every MONICA program:

```
"modules": {
  "soil_temperature": {"module": "DSSAT_ST_standalone"},
  "plugins": ["../plugins/amei"]
}
```

- Paths are relative to the working directory; `${VAR}`s are replaced.
- Without an extension the platform's is added, so one document works on Linux and Windows.
- The same library under two paths is loaded once. Two different libraries with a module of the same name are refused.
- A plugin must be built with the same MONICA version: a plugin built against another version of a process's interface is refused.

The Docker image sets `MONICA_MODULE_PLUGINS` to its copy of the AMEI plugin. To build the plugin yourself see [Building from source](https://zalf-rpm.github.io/monica-documentation/latest/user_guide/installation/building/index.md).

______________________________________________________________________

## Standalone: `monica-module`

`monica-module` runs one module without MONICA, day by day, on inputs from files:

```
monica-module run soil_temperature DSSAT_ST_standalone input.json out.csv
monica-module run evapotranspiration Monica_Reference_Evapotranspiration input.json out.csv
monica-module from-sim sim.json input.json    # a soil temperature input from a MONICA simulation
```

`input.json` holds the per-run inputs (site, soil profile) and names a daily CSV with one row per day; `out.csv` receives the module's outputs per day. `internal` runs MONICA's own soil temperature code standalone. `from-sim` writes a soil temperature input from a simulation's site, soil profile and climate. `monica-module` lists the modules it knows (with `MONICA_MODULE_PLUGINS` set, also those of the plugins).

______________________________________________________________________

## Which one do I want?

```
flowchart TB
    Q1{"Do you need MONICA<br/>(crop, soil water, nitrogen)?"}
    Q1 -->|"no, just the model on given inputs"| SA["standalone: monica-module"]
    Q1 -->|yes| Q2{"Should another model<br/>change MONICA's results?"}
    Q2 -->|"yes, replace MONICA's own"| INT["integrated: modules.soil_temperature.module"]
    Q2 -->|"no, only compare"| DRV["drivers: modules.soil_temperature_drivers"]
    Q2 -->|"no modules at all"| ASIS["MONICA as is: no modules section"]
```
