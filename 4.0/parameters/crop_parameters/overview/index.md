# Crop parameters

MONICA organizes crop-specific parameters into three sets:

- **[Species parameters](https://zalf-rpm.github.io/monica-documentation/latest/parameters/crop_parameters/species_parameters/index.md)** describe properties shared by a crop species, such as wheat.
- **[Cultivar parameters](https://zalf-rpm.github.io/monica-documentation/latest/parameters/crop_parameters/cultivar_parameters/index.md)** describe properties of a particular cultivar or crop type, such as winter wheat.
- **[Residue parameters](https://zalf-rpm.github.io/monica-documentation/latest/parameters/crop_parameters/crop_residue_parameters/index.md)** describe how the crop's residues decompose in the soil.

Together they make a crop. In a format 2 document the crops are entries of the `library`, named by an id that the worksteps refer to.

______________________________________________________________________

## Example: crops in the library

```
"include_base_path": "${MONICA_PARAMETERS}/",
"library": {
  "crops": {
    "WW": {
      "is_winter_crop": true,
      "species": {"include": "crops/wheat.json"},
      "cultivar": {"include": "crops/wheat/winter-wheat.json"},
      "residue": {"include": "crop-residues/wheat.json"}
    }
  }
}
```

In this example:

- `WW` is the id of a crop representing winter wheat. Ids are chosen by the document; they are not fixed identifiers built into MONICA.
- `is_winter_crop` identifies the crop as a winter crop.
- `species`, `cultivar` and `residue` are the three parameter sets, here included from the files of monica-parameters.

Each set can also be written inline (all its parameters as an object), or included with some values changed:

```
"cultivar": {
  "include": "crops/wheat/winter-wheat.json",
  "override": {"begin_sensitive_phase_heat_stress": [600, "°C d"]}
}
```

______________________________________________________________________

## Referencing a crop in the rotation

A sowing workstep names the crop by its id:

```
{"date": "1991-09-22", "type": "Sowing", "crop": "WW"}
```

The same crop can be sown in several cultivation methods and rotations. A crop can also be given inline in the sowing, `"crop": {"is_winter_crop": true, "species": {...}, "cultivar": {...}, "residue": {...}}`.

MONICA 3

In MONICA 3 the crops were the `crops` object of `crop.json` (`"cropParams": {"species": ..., "cultivar": ...}`, `"residueParams": ...`), included with `["include-from-file", "..."]` and referenced with `["ref", "crops", "WW"]`. `monica-run convert` turns such files into a format 2 document; see [Converting from MONICA 3](https://zalf-rpm.github.io/monica-documentation/latest/user_guide/configuration/converting_from_monica_3/index.md).

## Parameter loading

When a sowing workstep sows `WW`, MONICA

1. reads the species parameters from `crops/wheat.json`,
1. reads the cultivar parameters from `crops/wheat/winter-wheat.json`,
1. merges both into the complete crop parameter set,
1. reads the residue parameters from `crop-residues/wheat.json` as a separate set,
1. and uses the resulting crop from the day of sowing.

The species and cultivar parameters must be compatible. For example, lists describing developmental stages or crop organs must have matching lengths where required.

`monica-run resolve sim.jsonc resolved.jsonc` writes the document MONICA runs, with every include read and every override applied, so the crop's final parameters can be checked.

______________________________________________________________________

## Residue parameters

Residue parameters are not merged into the species and cultivar parameters. They remain a separate part of the crop.

MONICA uses them when organic matter from the crop is returned to the soil, for example during:

- harvest
- cutting
- incorporation of crop biomass
- other management operations that leave plant material in or on the soil

The amount of residue returned to the soil can also depend on the management workstep and its export settings.

______________________________________________________________________

## Resolving parameter-file paths

An `include` is relative to the document's `include_base_path`, which defaults to `${MONICA_PARAMETERS}/` (the environment variable `MONICA_PARAMETERS`, or else the `monica-parameters` directory of the release package). A path may also be absolute, and `${VAR}` is replaced by the environment variable `VAR`. See [Parameter reference](https://zalf-rpm.github.io/monica-documentation/latest/parameters/overview/index.md).

______________________________________________________________________

## Available crop parameter files

The parameter files are maintained in [monica-parameters](https://github.com/zalf-rpm/monica-parameters/tree/format2/crops); the `format2` branch has them in the format 2 names (the branch the release packages contain), `master` in the MONICA 3 names. MONICA 4 reads both.

- **Species files** are the JSON files directly inside the `crops` directory (e.g., `crops/wheat.json`).
- **Cultivar files** are inside subdirectories named after the species (e.g., `crops/wheat/winter-wheat.json`).
- **Residue files** are in the `crop-residues` directory (e.g., `crop-residues/wheat.json`).
