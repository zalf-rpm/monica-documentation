# Mineral fertilizer parameters

A mineral fertilizer parameter set defines how an applied amount of mineral nitrogen is distributed among urea-N, ammonium-N, and nitrate-N. The sets are in the `mineral-fertilizers/` directory of [monica-parameters](https://github.com/zalf-rpm/monica-parameters/tree/format2/mineral-fertilizers) (format 2 names on the `format2` branch, MONICA 3 names on `master`), one file per fertilizer. The amount of nitrogen applied is not part of the set: it is the `amount` [kgN ha-1] of a `MineralFertilization` workstep.

In a format 2 document the fertilizers are entries of `library.mineral_fertilizers`, named by an id, which the worksteps refer to:

```
"library": {
  "mineral_fertilizers": {
    "AN": {"include": "mineral-fertilizers/AN.json"}
  }
},
"rotation": [
  {"worksteps": [
    {"date": "1993-04-10", "type": "MineralFertilization", "fertilizer": "AN", "amount": [40, "kg N ha-1"]}
  ]}
]
```

The same kind of set is the fertilizer of the automatic N-min fertilization, `parameters.simulation.n_min_fertilizer` ([Simulation parameters](https://zalf-rpm.github.io/monica-documentation/latest/parameters/general_parameters/simulation_parameters/index.md)).

______________________________________________________________________

## List of mineral fertilizer parameters

| Format 2 name | Value  | Unit | Description                                                                                   | MONICA 3 name          | Example (format 2)           |
| ------------- | ------ | ---- | --------------------------------------------------------------------------------------------- | ---------------------- | ---------------------------- |
| `id`          | text   |      | Identifier of the parameter set. It normally matches the JSON filename without its extension. |                        | `"id": "AN"`                 |
| `name`        | text   |      | Full descriptive name of the fertilizer                                                       |                        | `"name": "Ammonium Nitrate"` |
| `urea`        | number | 0-1  | Fraction of the applied nitrogen added as carbamide-N (urea-N)                                | `Carbamid`, `carbamid` | `"urea": 0`                  |
| `nh4`         | number | 0-1  | Fraction of the applied nitrogen added as ammonium-N                                          | `NH4`                  | `"nh4": 0.5`                 |
| `no3`         | number | 0-1  | Fraction of the applied nitrogen added as nitrate-N                                           | `NO3`                  | `"no3": 0.5`                 |

Note

`urea`, `nh4`, and `no3` describe the distribution of the applied nitrogen among the three nitrogen forms. They do not describe the nitrogen concentration of the fertilizer product.

Warning

The three fractions should normally sum to approximately `1.0`. MONICA neither checks nor normalizes their sum.

Most supplied files sum to `1.0`, apart from insignificant floating-point differences. However, the current `ALZON` values sum to approximately `0.99666`, and the current `NS` values sum to approximately `1.03833`.

______________________________________________________________________

## Available mineral fertilizers

The sets of the `format2` branch of monica-parameters, with their nitrogen forms:

| Id      | Name                                                       | `urea`  | `nh4` | `no3`   | Sum    |
| ------- | ---------------------------------------------------------- | ------- | ----- | ------- | ------ |
| `AHLS`  | Ammoniumnitrat-Harnstoff-Lösung + Ammoniumthiosulfat, 27-3 | 0.48    | 0.3   | 0.22    | 1      |
| `ALZON` | Alzon flüssig-S                                            | 0.45833 | 0.33  | 0.20833 | 0.9967 |
| `AN`    | Ammonium Nitrate                                           | 0       | 0.5   | 0.5     | 1      |
| `AP`    | Ammonium Phosphate                                         | 0       | 1     | 0       | 1      |
| `AS`    | Ammonium Sulphate                                          | 0       | 1     | 0       | 1      |
| `ASH`   | Ammonsulfat-Harnstoff, 'Piamon'                            | 0.77    | 0.23  | 0       | 1      |
| `CF4`   | Compound fertilizer (43% NO3, 57% NH4)                     | 0       | 0.565 | 0.435   | 1      |
| `CP1`   | Compound fertilizer (0% NO3, 100% NH4)                     | 0       | 1     | 0       | 1      |
| `CP2`   | Compound fertilizer (35% NO3, 65% NH4)                     | 0       | 0.65  | 0.35    | 1      |
| `CP3`   | Compound fertilizer (50% NO3, 50% NH4)                     | 0       | 0.5   | 0.5     | 1      |
| `NPK`   | NPK-Dünger                                                 | 0       | 0.66  | 0.34    | 1      |
| `NS`    | Stickstoffdüngerlösung mit Schwefel, Piasan 24 S           | 0.5     | 0.33  | 0.20833 | 1.038  |
| `PN`    | Potassium Nitrate                                          | 0       | 0     | 1       | 1      |
| `U`     | Urea                                                       | 1       | 0     | 0       | 1      |
| `UAN`   | Urea Ammonium Nitrate                                      | 0.5     | 0.25  | 0.25    | 1      |
| `UAS`   | Urea Ammonium Sulphate                                     | 0.82    | 0.18  | 0       | 1      |
| `UNI`   | Urea (nitrification inhibitor)                             | 1       | 0     | 0       | 1      |

______________________________________________________________________

## Example: `mineral-fertilizers/AN.json`

```
{"urea": 0, "nh4": 0.5, "no3": 0.5, "id": "AN", "name": "Ammonium Nitrate"}
```
