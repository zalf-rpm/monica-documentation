# Organic fertilizer parameters

An organic fertilizer parameter set describes one organic material: its dry matter content, mineral nitrogen content, allocation to the organic matter pools, C:N ratios, and decomposition rates. The sets are in the `organic-fertilizers/` directory of [monica-parameters](https://github.com/zalf-rpm/monica-parameters/tree/format2/organic-fertilizers) (format 2 names on the `format2` branch, MONICA 3 names on `master`).

In a format 2 document the fertilizers are entries of `library.organic_fertilizers`, named by an id, which `OrganicFertilization` worksteps refer to:

```
"library": {
  "organic_fertilizers": {
    "CADLM": {"include": "organic-fertilizers/CADLM.json"}
  }
},
"rotation": [
  {"worksteps": [
    {"date": "1993-12-16", "type": "OrganicFertilization", "fertilizer": "CADLM", "amount": [30000, "kgFM ha-1"], "incorporate": true}
  ]}
]
```

A value may be written with its unit (`[0.289, "kg DM kg FM-1"]`); MONICA 4 checks and converts it. The MONICA 3 files also had a description as a third element of such a value; the `format2` branch leaves it out, MONICA 4 ignores it.

______________________________________________________________________

## List of organic fertilizer parameters

| Format 2 name                           | Value  | Unit        | Description                                                                                                                                                                                                        | MONICA 3 name                                             | Example (format 2)                                                         |
| --------------------------------------- | ------ | ----------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ | --------------------------------------------------------- | -------------------------------------------------------------------------- |
| `id`                                    | text   |             | Short identifier used to reference the organic fertilizer in management configurations                                                                                                                             |                                                           | `"id": "CADLM"`                                                            |
| `name`                                  | text   |             | Full descriptive name of the organic material                                                                                                                                                                      |                                                           | `"name": "cattle deep-litter manure"`                                      |
| `aom_dry_matter_content`                | number | kgDM kgFM-1 | Dry matter content of the organic material as a fraction of fresh mass                                                                                                                                             | `AOM_DryMatterContent`                                    | `"aom_dry_matter_content": [0.289000004529953, "kg DM kg FM-1"]`           |
| `aom_nh4_content`                       | number | kgN kgDM-1  | Ammonium nitrogen content per unit of dry matter                                                                                                                                                                   | `AOM_NH4Content`                                          | `"aom_nh4_content": [0.007000000216066837, "kg N kg DM-1"]`                |
| `aom_no3_content`                       | number | kgN kgDM-1  | Nitrate nitrogen content per unit of dry matter                                                                                                                                                                    | `AOM_NO3Content`                                          | `"aom_no3_content": [0, "kg N kg DM-1"]`                                   |
| `aom_urea_content`                      | number | kgN kgDM-1  | Urea nitrogen content of the material (hydrolyzed to ammonium in the soil)                                                                                                                                         | `AOM_CarbamidContent`, `aom_carbamid_content`             |                                                                            |
| `organic_carbon_content`                | number | kgC kgDM-1  | Organic carbon content of the dry matter. If it is missing or not greater than zero, MONICA uses 0.45 kgC kgDM-1.                                                                                                  | `CorgContent`, `corg_content`                             |                                                                            |
| `n_concentration`                       | number | kgN kgDM-1  | Nitrogen concentration supplied with the added organic matter. It is currently `0` in the organic fertilizer parameter files. Organic nitrogen is represented through the AOM pool fractions and their C:N ratios. | `NConcentration`                                          | `"n_concentration": 0`                                                     |
| `aom_fast_decomposition_coeff_standard` | number | d-1         | Decomposition rate coefficient of the fast AOM pool under standard conditions                                                                                                                                      | `AOM_FastDecCoeffStandard`, `aom_fast_dec_coeff_standard` | `"aom_fast_decomposition_coeff_standard": [0.0020000000949949026, "d-1"]`  |
| `aom_slow_decomposition_coeff_standard` | number | d-1         | Decomposition rate coefficient of the slow AOM pool under standard conditions                                                                                                                                      | `AOM_SlowDecCoeffStandard`, `aom_slow_dec_coeff_standard` | `"aom_slow_decomposition_coeff_standard": [0.00019999999494757503, "d-1"]` |
| `part_aom_to_aom_fast`                  | number | kg kg-1     | Fraction of the added organic matter assigned to the rapidly decomposing pool                                                                                                                                      | `PartAOM_to_AOM_Fast`                                     | `"part_aom_to_aom_fast": [0.18000000715255737, "kg kg-1"]`                 |
| `part_aom_to_aom_slow`                  | number | kg kg-1     | Fraction of the added organic matter assigned to the slowly decomposing pool                                                                                                                                       | `PartAOM_to_AOM_Slow`                                     | `"part_aom_to_aom_slow": [0.7200000286102295, "kg kg-1"]`                  |
| `cn_ratio_aom_fast`                     | number | 1           | Carbon to nitrogen ratio of the rapidly decomposing AOM pool                                                                                                                                                       | `CN_Ratio_AOM_Fast`                                       | `"cn_ratio_aom_fast": 7.300000190734863`                                   |
| `cn_ratio_aom_slow`                     | number | 1           | Carbon to nitrogen ratio of the slowly decomposing AOM pool                                                                                                                                                        | `CN_Ratio_AOM_Slow`                                       | `"cn_ratio_aom_slow": 100`                                                 |
| `part_aom_slow_to_smb_fast`             | number | kg kg-1     | Fraction of slow AOM consumed by the fast soil microbial biomass pool                                                                                                                                              | `PartAOM_Slow_to_SMB_Fast`                                | `"part_aom_slow_to_smb_fast": [1, "kg kg-1"]`                              |
| `part_aom_slow_to_smb_slow`             | number | kg kg-1     | Fraction of slow AOM consumed by the slow soil microbial biomass pool                                                                                                                                              | `PartAOM_Slow_to_SMB_Slow`                                | `"part_aom_slow_to_smb_slow": [0, "kg kg-1"]`                              |

Allocation of added organic matter

`part_aom_to_aom_fast` and `part_aom_to_aom_slow` do not have to sum to 1.0.

When their sum is less than `1.0`, the positive remainder is assigned directly to MONICA's fast soil organic matter (`SOM_Fast`) pool. It does not represent material lost during application.

Values whose sum exceeds `1.0` should be avoided. In that case, the direct `SOM_Fast` contribution is clamped to zero, but the fast and slow AOM allocations are not reduced.

Nitrogen representation

For the organic fertilizer files, the configured pool fractions and C:N ratios determine the organic nitrogen associated with the AOM pools. `aom_nh4_content` and `aom_no3_content` specify the directly added mineral nitrogen fractions.

Dynamic calculation of `cn_ratio_aom_fast` is used for crop-residue parameters whose configured fast-pool C:N ratio is zero. It is not the normal behavior for the organic fertilizers listed below.

______________________________________________________________________

## Available organic fertilizers

The sets of the `format2` branch of monica-parameters:

| Id      | Name                             | Dry matter (kgDM kgFM-1) | NH4 (kgN kgDM-1) | Fast decomposition (d-1) | Fast AOM share |
| ------- | -------------------------------- | ------------------------ | ---------------- | ------------------------ | -------------- |
| `ASH`   | Wood ashes                       | 1.000                    | 0.000            | 0.00200                  | 0.10           |
| `CADLM` | cattle deep-litter manure        | 0.289                    | 0.007            | 0.00200                  | 0.18           |
| `CAM`   | cattle manure                    | 0.196                    | 0.007            | 0.00200                  | 0.18           |
| `CAS`   | cattle slurry                    | 0.103                    | 0.032            | 0.00200                  | 0.18           |
| `CAU`   | cattle urine                     | 0.033                    | 0.146            | 0.00200                  | 0.18           |
| `DGDLM` | duck or goose deep-litter manure | 0.350                    | 0.024            | 0.00200                  | 0.18           |
| `GWC`   | green-waste compost              | 0.500                    | 0.002            | 0.00200                  | 0.18           |
| `HODLM` | horse deep-litter manure         | 0.260                    | 0.008            | 0.00200                  | 0.18           |
| `MC`    | mushroom compost                 | 0.390                    | 0.000            | 0.00200                  | 0.18           |
| `MS`    | maize straw                      | 0.850                    | 0.000            | 0.00200                  | 0.18           |
| `OIC`   | oilseed-rape cake fert. (5-1-10) | 0.900                    | 0.000            | 0.05000                  | 0.62           |
| `PIDLM` | pig deep-litter manure           | 0.330                    | 0.009            | 0.00200                  | 0.18           |
| `PIM`   | pig manue                        | 0.039                    | 0.014            | 0.00200                  | 0.18           |
| `PIS`   | pig slurry                       | 0.054                    | 0.068            | 0.00200                  | 0.18           |
| `PIU`   | pig urine                        | 0.020                    | 0.162            | 0.00200                  | 0.18           |
| `PIUDK` | pig slurry-DK                    | 0.050                    | 0.080            | 0.00200                  | 0.18           |
| `PLW`   | potato liquid waste              | 0.020                    | 0.028            | 0.00200                  | 0.18           |
| `PODLM` | poultry deep-litter manure       | 0.633                    | 0.037            | 0.00200                  | 0.18           |
| `POM`   | poultry manure                   | 0.400                    | 0.019            | 0.00200                  | 0.18           |
| `SOY`   | soybean straw                    | 0.850                    | 0.000            | 0.00200                  | 0.18           |
| `SS`    | sewage sludge                    | 0.141                    | 0.089            | 0.00200                  | 0.18           |
| `TUDLM` | turkey deep-litter manure        | 0.480                    | 0.038            | 0.00200                  | 0.18           |
| `WEEDS` | weeds                            | 0.850                    | 0.000            | 0.00200                  | 0.18           |
| `WS`    | wheat straw                      | 0.850                    | 0.000            | 0.00200                  | 0.18           |

______________________________________________________________________

## Example: `organic-fertilizers/CADLM.json`

```
{
  "aom_dry_matter_content": [0.289000004529953, "kg DM kg FM-1"],
  "aom_fast_decomposition_coeff_standard": [0.0020000000949949026, "d-1"],
  "aom_nh4_content": [0.007000000216066837, "kg N kg DM-1"],
  "aom_no3_content": [0, "kg N kg DM-1"],
  "aom_slow_decomposition_coeff_standard": [0.00019999999494757503, "d-1"],
  "cn_ratio_aom_fast": 7.300000190734863,
  "cn_ratio_aom_slow": 100,
  "n_concentration": 0,
  "part_aom_slow_to_smb_fast": [1, "kg kg-1"],
  "part_aom_slow_to_smb_slow": [0, "kg kg-1"],
  "part_aom_to_aom_fast": [0.18000000715255737, "kg kg-1"],
  "part_aom_to_aom_slow": [0.7200000286102295, "kg kg-1"],
  "id": "CADLM",
  "name": "cattle deep-litter manure"
}
```
