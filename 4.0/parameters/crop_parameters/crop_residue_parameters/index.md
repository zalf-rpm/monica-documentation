# Crop residue parameters

Crop residue parameters determine how plant material is divided between added organic matter (AOM) pools, how those pools decompose, and how residue carbon and nitrogen enter the soil organic matter (SOM) model. They are the `residue` of a crop (see [Crop parameters](https://zalf-rpm.github.io/monica-documentation/latest/parameters/crop_parameters/overview/index.md)).

The parameters are used for material returned after harvest, cutting, root turnover, or incorporation of an entire crop.

The tables list each parameter by its format 2 name, the unit MONICA 4 reads it in, and its MONICA 3 name, which MONICA 4 still reads (with a warning). The examples are the wheat values from `crop-residues/wheat.json` of the `format2` branch of [monica-parameters](https://github.com/zalf-rpm/monica-parameters/tree/format2).

______________________________________________________________________

## Conventions

- *number* is any JSON number. Shares are fractions from `0` to `1` (`[80, "%"]` gives a percentage).

- A number is in the unit shown; it may also be written with its unit:

  ```
  "aom_dry_matter_content": [1.0, "kg DM kg FM-1"]
  ```

  MONICA 4 checks the unit and converts it if it fits (an error if it doesn't). MONICA 3 files also had a description as a third element, `[1.0, "kg DM kg FM-1", "Dry matter content ..."]`; MONICA 4 still reads such a value, the description is ignored.

  - Parameters that are left out keep their default value, zero for most of them. A zero value is not necessarily meaningful or safe for every parameter.

______________________________________________________________________

## General parameters

| Format 2 name  | Value | Unit | Description                                                                            | MONICA 3 name | Example (format 2)   |
| -------------- | ----- | ---- | -------------------------------------------------------------------------------------- | ------------- | -------------------- |
| `species`      | text  |      | Crop species associated with the residue parameter set                                 |               | `"species": "wheat"` |
| `residue_type` | text  |      | Optional identifier for the residue type or parameter variant, such as straw or roots. | `residueType` | `"residue_type": ""` |

______________________________________________________________________

## Residue composition

| Format 2 name            | Value  | Unit        | Description                                                                                                                                                                                                                         | MONICA 3 name                                 | Example (format 2)                                 |
| ------------------------ | ------ | ----------- | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | --------------------------------------------- | -------------------------------------------------- |
| `aom_dry_matter_content` | number | kgDM kgFM-1 | Residue dry-matter fraction relative to fresh mass. A value of `1` represents completely dry material.                                                                                                                              | `AOM_DryMatterContent`                        | `"aom_dry_matter_content": [1, "kg DM kg FM-1"]`   |
| `organic_carbon_content` | number | kgC kgDM-1  | Organic carbon content per unit residue dry matter. If the value is missing, zero, or negative, MONICA uses `0.45 kg C kg-1 DM`.                                                                                                    | `CorgContent`, `corg_content`                 | `"organic_carbon_content": [0.46, "kg C kg DM-1"]` |
| `n_concentration`        | number | kgN kgDM-1  | Nitrogen concentration used to derive the organic-pool C:N balance. When residues originate from a simulated crop, MONICA normally supplies the crop's dynamically calculated residue N concentration instead of this static value. | `NConcentration`                              | `"n_concentration": [0.005, "kg N kg DM-1"]`       |
| `aom_nh4_content`        | number | kgN kgDM-1  | Ammonium nitrogen content per unit residue dry matter. This nitrogen is added directly to the soil ammonium pool.                                                                                                                   | `AOM_NH4Content`                              | `"aom_nh4_content": [0.0002, "kg N kg DM-1"]`      |
| `aom_no3_content`        | number | kgN kgDM-1  | Nitrate nitrogen content per unit residue dry matter. This nitrogen is added directly to the soil nitrate pool.                                                                                                                     | `AOM_NO3Content`                              | `"aom_no3_content": [0.0001, "kg N kg DM-1"]`      |
| `aom_urea_content`       | number | kgN kgDM-1  | Carbamide/urea nitrogen content per unit residue dry matter. This is normally zero for crop residues.                                                                                                                               | `AOM_CarbamidContent`, `aom_carbamid_content` |                                                    |

______________________________________________________________________

## AOM pool allocation

Residue organic carbon is divided between a rapidly decomposing AOM pool and a slowly decomposing AOM pool.

| Format 2 name          | Value  | Unit    | Description                                                                         | MONICA 3 name         | Example (format 2)                          |
| ---------------------- | ------ | ------- | ----------------------------------------------------------------------------------- | --------------------- | ------------------------------------------- |
| `part_aom_to_aom_fast` | number | kg kg-1 | Fraction of the residue organic matter assigned to the rapidly decomposing AOM pool | `PartAOM_to_AOM_Fast` | `"part_aom_to_aom_fast": [0.12, "kg kg-1"]` |
| `part_aom_to_aom_slow` | number | kg kg-1 | Fraction of the residue organic matter assigned to the slowly decomposing AOM pool  | `PartAOM_to_AOM_Slow` | `"part_aom_to_aom_slow": [0.88, "kg kg-1"]` |

These two fractions should normally sum to `1`:

```
part_aom_to_aom_fast + part_aom_to_aom_slow = 1
```

______________________________________________________________________

## Decomposition coefficients

| Format 2 name                           | Value  | Unit | Description                                                                                  | MONICA 3 name                                             | Example (format 2)                                         |
| --------------------------------------- | ------ | ---- | -------------------------------------------------------------------------------------------- | --------------------------------------------------------- | ---------------------------------------------------------- |
| `aom_fast_decomposition_coeff_standard` | number | d-1  | Decomposition rate coefficient of the rapidly decomposing AOM pool under standard conditions | `AOM_FastDecCoeffStandard`, `aom_fast_dec_coeff_standard` | `"aom_fast_decomposition_coeff_standard": [0.012, "d-1"]`  |
| `aom_slow_decomposition_coeff_standard` | number | d-1  | Decomposition rate coefficient of the slowly decomposing AOM pool under standard conditions  | `AOM_SlowDecCoeffStandard`, `aom_slow_dec_coeff_standard` | `"aom_slow_decomposition_coeff_standard": [0.0012, "d-1"]` |

Actual decomposition is additionally affected by environmental conditions and soil organic matter model parameters.

______________________________________________________________________

## AOM carbon-to-nitrogen ratios

| Format 2 name       | Value  | Unit | Description                                                                                                                                                                                                                       | MONICA 3 name       | Example (format 2)              |
| ------------------- | ------ | ---- | --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ------------------- | ------------------------------- |
| `cn_ratio_aom_fast` | number | 1    | Carbon to nitrogen ratio of the rapidly decomposing AOM pool. For crop residues, set this to `0`. MONICA then calculates the fast-pool C:N ratio dynamically from the residue carbon and supplied residue nitrogen concentration. | `CN_Ratio_AOM_Fast` | `"cn_ratio_aom_fast": [0, "1"]` |
| `cn_ratio_aom_slow` | number | 1    | Carbon to nitrogen ratio of the slowly decomposing AOM pool. This value must be greater than zero when `part_aom_to_aom_slow` is greater than zero.                                                                               | `CN_Ratio_AOM_Slow` | `"cn_ratio_aom_slow": 80`       |

### `cn_ratio_aom_fast = 0`

MONICA uses a fast-pool C:N ratio of zero as a marker that the material is a crop residue.

For crop residues, MONICA calculates the fast-pool C:N ratio dynamically from:

- residue organic-carbon content
- residue dry-matter content
- the supplied residue nitrogen concentration
- the fast and slow AOM allocation fractions
- `cn_ratio_aom_slow`
- the configured maximum C:N ratio of the fast AOM pool

A nonzero `cn_ratio_aom_fast` causes the material to follow the fixed C:N organic fertilizer pathway instead. Therefore, crop residue files should normally use:

```
"cn_ratio_aom_fast": 0
```

The crop residue files of monica-parameters had fixed ratios until 2023; the `format2` branch keeps each old value next to the 0 as `"x-cn_ratio_aom_fast_before": 80` (MONICA ignores `x-` keys).

______________________________________________________________________

## Transfer to soil microbial biomass

| Format 2 name               | Value  | Unit    | Description                                                                         | MONICA 3 name              | Example (format 2)                              |
| --------------------------- | ------ | ------- | ----------------------------------------------------------------------------------- | -------------------------- | ----------------------------------------------- |
| `part_aom_slow_to_smb_fast` | number | kg kg-1 | Fraction of decomposed slow-ppol AOM routed to the fast soil microbial biomass pool | `PartAOM_Slow_to_SMB_Fast` | `"part_aom_slow_to_smb_fast": [0.5, "kg kg-1"]` |
| `part_aom_slow_to_smb_slow` | number | kg kg-1 | Fraction of decomposed slow-pool AOM routed to the slow soil microbial biomass pool | `PartAOM_Slow_to_SMB_Slow` | `"part_aom_slow_to_smb_slow": [0.5, "kg kg-1"]` |

These fractions should normally sum to `1`:

```
part_aom_slow_to_smb_fast + part_aom_slow_to_smb_slow = 1
```

______________________________________________________________________

## Dynamically calculated residue nitrogen

When MONICA returns material from a simulated crop to the soil, the residue nitrogen concentration is normally calculated from the crop's current biomass and nitrogen state.

This applies to operations such as:

- harvesting and returning residues
- cutting and leaving cut material on the field
- incorporating the current crop
- transferring dead root biomass to soil organic matter

In these cases, the calculated crop-residue N concentration is passed to the soil organic matter model, and the static `n_concentration` property in the residue file does not determine the residue N concentration.

`n_concentration` can still be relevant when the parameter object is applied through a generic organic matter or organic fertilizer workflow.

______________________________________________________________________

## Default organic carbon content

If `organic_carbon_content` is missing or not greater than zero, MONICA uses:

```
organic_carbon_content = 0.45 kg C kg⁻¹ DM
```

A positive value explicitly supplied in the JSON overrides this fallback.

______________________________________________________________________

## Available crop residue files

The [`crop-residues` directory of monica-parameters](https://github.com/zalf-rpm/monica-parameters/tree/format2/crop-residues) (branch `format2`; `master` has the same sets with the MONICA 3 names) contains residue parameter sets for wheat, maize, rye, potato, clover-grass ley, and many other crops.

______________________________________________________________________

## Example: `crop-residues/wheat.json`

```
{
  "aom_dry_matter_content": [1, "kg DM kg FM-1"],
  "aom_fast_decomposition_coeff_standard": [0.012, "d-1"],
  "aom_nh4_content": [0.0002, "kg N kg DM-1"],
  "aom_no3_content": [0.0001, "kg N kg DM-1"],
  "aom_slow_decomposition_coeff_standard": [0.0012, "d-1"],
  "cn_ratio_aom_fast": [0, "1"],
  "cn_ratio_aom_slow": 80,
  "n_concentration": [0.005, "kg N kg DM-1"],
  "organic_carbon_content": [0.46, "kg C kg DM-1"],
  "part_aom_slow_to_smb_fast": [0.5, "kg kg-1"],
  "part_aom_slow_to_smb_slow": [0.5, "kg kg-1"],
  "part_aom_to_aom_fast": [0.12, "kg kg-1"],
  "part_aom_to_aom_slow": [0.88, "kg kg-1"],
  "residue_type": "",
  "species": "wheat"
}
```

`species` and `residue_type` name the residue; MONICA doesn't use them in the simulation.

______________________________________________________________________

## Consistency requirements

Before using a crop residue parameter object, verify that:

- `aom_dry_matter_content` lies between `0` and `1`.
- `organic_carbon_content` lies between `0` and `1`, or is omitted to use the `0.45` fallback.
- `n_concentration`, `aom_nh4_content`, `aom_no3_content`, and `aom_urea_content` are non-negative.
- `part_aom_to_aom_fast` and `part_aom_to_aom_slow` lie between `0` and `1`.
- `part_aom_to_aom_fast` + `part_aom_to_aom_slow` normally equals `1`.
- `aom_fast_decomposition_coeff_standard` and `aom_slow_decomposition_coeff_standard` are non-negative.
- `cn_ratio_aom_fast` is `0` for crop residues.
- `cn_ratio_aom_slow` is greater than zero when the slow-pool fraction is greater than zero.
- `part_aom_slow_to_smb_fast` and `part_aom_slow_to_smb_slow` lie between `0` and `1`.
- `part_aom_slow_to_smb_fast` + `part_aom_slow_to_smb_slow` normally equals `1`.
- Values with a unit use one that fits the parameter (MONICA 4 reports an error otherwise).

______________________________________________________________________

## Current implementation limitations

- For simulated crop residues, the crop's calculated residue N concentration normally overrides the static `n_concentration` value.
- When MONICA writes residue parameters in the MONICA 3 names (a saved model state), `aom_urea_content` is missing (MONICA 3 wrote `AOM_NO3Content` twice instead; MONICA 4 reproduces this). A state saved and loaded again therefore has no urea in such a set.
