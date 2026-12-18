# Parameter reference

This part of the documentation lists MONICA's parameters: what they mean, their unit, and their name in format 2 and in MONICA 3. The pages are grouped like the parameter files of [monica-parameters](https://github.com/zalf-rpm/monica-parameters):

| Parameter set      | In a format 2 document           | File in monica-parameters         | Page                                                                                                                                                            |
| ------------------ | -------------------------------- | --------------------------------- | --------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Species            | `library.crops.ID.species`       | `crops/<species>.json`            | [Species parameters](https://zalf-rpm.github.io/monica-documentation/latest/parameters/crop_parameters/species_parameters/index.md)                             |
| Cultivar           | `library.crops.ID.cultivar`      | `crops/<species>/<cultivar>.json` | [Cultivar parameters](https://zalf-rpm.github.io/monica-documentation/latest/parameters/crop_parameters/cultivar_parameters/index.md)                           |
| Crop residue       | `library.crops.ID.residue`       | `crop-residues/<species>.json`    | [Crop residue parameters](https://zalf-rpm.github.io/monica-documentation/latest/parameters/crop_parameters/crop_residue_parameters/index.md)                   |
| Mineral fertilizer | `library.mineral_fertilizers.ID` | `mineral-fertilizers/<id>.json`   | [Mineral fertilizer parameters](https://zalf-rpm.github.io/monica-documentation/latest/parameters/management_parameters/mineral_fertilizer_parameters/index.md) |
| Organic fertilizer | `library.organic_fertilizers.ID` | `organic-fertilizers/<id>.json`   | [Organic fertilizer parameters](https://zalf-rpm.github.io/monica-documentation/latest/parameters/management_parameters/organic_fertilizer_parameters/index.md) |
| Simulation         | `parameters.simulation`          | -                                 | [Simulation parameters](https://zalf-rpm.github.io/monica-documentation/latest/parameters/general_parameters/simulation_parameters/index.md)                    |
| Crop module        | `parameters.crop_module`         | `general/crop.json`               | [Crop module parameters](https://zalf-rpm.github.io/monica-documentation/latest/parameters/general_parameters/crop_parameters/index.md)                         |
| Environment        | `parameters.environment`         | `general/environment.json`        | [Environment parameters](https://zalf-rpm.github.io/monica-documentation/latest/parameters/general_parameters/environment_parameters/index.md)                  |
| Soil moisture      | `parameters.soil_moisture`       | `general/soil-moisture.json`      | [Soil moisture parameters](https://zalf-rpm.github.io/monica-documentation/latest/parameters/soil_parameters/soil_moisture_parameters/index.md)                 |
| Soil organic       | `parameters.soil_organic`        | `general/soil-organic.json`       | [Soil organic parameters](https://zalf-rpm.github.io/monica-documentation/latest/parameters/soil_parameters/soil_organic_parameters/index.md)                   |
| Soil temperature   | `parameters.soil_temperature`    | `general/soil-temperature.json`   | [Soil temperature parameters](https://zalf-rpm.github.io/monica-documentation/latest/parameters/soil_parameters/soil_temperature_parameters/index.md)           |
| Soil transport     | `parameters.soil_transport`      | `general/soil-transport.json`     | [Soil transport parameters](https://zalf-rpm.github.io/monica-documentation/latest/parameters/soil_parameters/soil_transport_parameters/index.md)               |

The site, the soil profile, the worksteps, the climate and output options are described in the [Configuration](https://zalf-rpm.github.io/monica-documentation/latest/user_guide/configuration/overview/index.md) pages. [All names](https://zalf-rpm.github.io/monica-documentation/latest/parameters/format2_reference/index.md) is the complete list of every key MONICA reads, generated from MONICA itself.

______________________________________________________________________

## Giving a parameter set

A parameter set can be written in three ways:

```
// inline: all its values
"soil_transport": {"ad": 0.002, "diffusion_coefficient_standard": 0.000214, "dispersion_length": 0.049},

// included from a file (relative to include_base_path)
"soil_moisture": {"include": "general/soil-moisture.json"},

// included, with some values changed
"soil_organic": {"include": "general/soil-organic.json", "override": {"q10_factor": 2.9}}
```

An include is relative to the document's `include_base_path`, which defaults to `${MONICA_PARAMETERS}/`. `${VAR}` is replaced by the environment variable `VAR`. When `MONICA_PARAMETERS` isn't set, MONICA looks for a `monica-parameters` directory next to the directory of its program, then in it – the layout of the [release packages](https://zalf-rpm.github.io/monica-documentation/latest/user_guide/installation/release_packages/index.md), where `bin/` and `monica-parameters/` are side by side.

The servers also accept a set by its hash, `{"sha256": "..."}`, if they have seen it before; see [MONICA servers](https://zalf-rpm.github.io/monica-documentation/latest/user_guide/advanced/monica_server/index.md).

______________________________________________________________________

## Defaults: the general parameters

A document may leave out any of the sets `crop_module`, `environment`, `soil_moisture`, `soil_organic`, `soil_temperature`, `soil_transport` and `simulation`, and any parameter within a set. What is left out has MONICA's default value. For the general sets, MONICA's defaults are exactly the values of the `general/*.json` files of monica-parameters (MONICA's tests check this), so

```
"parameters": {}
```

runs with the general parameters, without reading any file. Only the parameters that differ need to be written:

```
"parameters": {
  "environment": {"leaching_depth": 2.0}
}
```

The soil tables of monica-parameters (`soil/CapillaryRiseRates.json`, `SoilCharacteristicData.json`, `SoilCharacteristicModifier.json`) are built into MONICA 4 as well; a file of that name in `${MONICA_PARAMETERS}/soil/` is read instead. MONICA 4 therefore needs monica-parameters only for what a document includes from it (crops, fertilizers, ...).

Different from MONICA 3

In MONICA 3 a set missing from the configuration got the C++ code's built-in values, many of them zero (without the crop module parameters, for example, crops hardly grow). MONICA 4's defaults are the general parameters.

______________________________________________________________________

## Units

Each parameter has a unit, shown in the tables. A plain number is in that unit. `[value, "unit"]` gives the value in another unit, which MONICA converts if it fits:

```
"max_crop_height": [83, "cm"],             // 0.83 m
"critical_moisture_depth": [30, "cm"],     // 0.3 m
"trigger_below_nfc": [50, "%"]             // 0.5
```

A unit that doesn't fit the parameter is an error (`[40, "kg N"]` for an amount in kgN ha-1). Shares are always fractions (0–1); a percentage is written `[80, "%"]`. A unit marked *(guess)* is not documented in MONICA's code; MONICA accepts only exactly that unit for it and doesn't convert.

In MONICA 3 the unit was only documentation: MONICA read the number and ignored the unit, which could hide mistakes. The parameter files keep their units on the `format2` branch, as documentation; MONICA 4 checks them.

______________________________________________________________________

## Names: format 2 and MONICA 3

Format 2 names are lower case with underscores (`begin_sensitive_phase_heat_stress`); MONICA 3 used CamelCase and other spellings (`BeginSensitivePhaseHeatStress`). The tables give both. MONICA 4 reads the MONICA 3 names too and warns about each; `monica-run convert` writes a format 2 document with the new names, and `monica-run convert-parameters DIR` converts a directory of parameter files.

The true/false switches follow one rule: a switch that turns a process or a variant of MONICA on is called `use_...` (`use_frost_kill`, `use_texture_kr`), a property of a thing `is_...` (`is_winter_crop`), and the options of worksteps and files have no prefix (`export`, `incorporate`).

Keys that start with `x-` are ignored (for notes and scripts). Any other key MONICA doesn't know is an error that names the closest known key.

______________________________________________________________________

## monica-parameters: two branches

[monica-parameters](https://github.com/zalf-rpm/monica-parameters) holds the parameter files:

- the branch **`format2`** in the format 2 names. The release packages of MONICA 4 contain it.
- the branch **`master`** in the MONICA 3 names, for MONICA 3 (which reads only those). MONICA 4 reads it too.

Both give the same results. The `format2` branch was converted from `master` with `monica-run convert-parameters`; keys that no MONICA reads are kept there as `x-...`.

______________________________________________________________________

## Editor support

MONICA 4 can write a JSON Schema of format 2, `monica-run schema monica-format2.schema.json`. With it, an editor such as VS Code completes the names, shows each parameter's unit, and checks the values while typing: put `"$schema": "monica-format2.schema.json"` (the path to the file) at the top of a document.
