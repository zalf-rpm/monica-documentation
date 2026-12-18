# ICASA output codes (AgMIP, AMEI)

AgMIP exercises and the AMEI model intercomparisons ask for their results under ICASA codes (v4.1): `LAID`, `CWAD`, `ETAD`, `ADAT`, `CWAM`, ... MONICA has most of these values under its own [output names](https://zalf-rpm.github.io/monica-documentation/latest/user_guide/configuration/outputs/#output-names). The built-in set `monica:icasa` defines the codes as MONICA output names, so a document can ask for them directly. It is not on by default; a document switches it on in `library.outputs`:

```
"library": {"outputs": {"include": "monica:icasa"}},
"output": {
  "file": "icasa-out.csv",
  "file_per_event": true,
  "events": [
    {"event": "daily", "columns": ["date", "LAID", "CWAD", "GWAD", "ETAD", "EPAD", "ESAD", "RND",
                                   ["SWLD", [1, 20]], ["TSAV", [1, 20]], ["SNLD", [1, 20]]]},
    {"event": "Sowing",    "columns": ["PDATE"]},
    {"event": "emergence", "columns": ["PLDAE"]},
    {"event": "anthesis",  "columns": ["ADAT", "CWAA", "CNAA"]},
    {"event": "maturity",  "columns": ["MDAT", "CWAM", "GWAM", "CNAM", "GNAM"]},
    {"event": "Harvest",   "columns": ["HWAM"]},
    {"event": {"from": "Sowing", "to": "maturity"},
     "columns": ["LAIX", "RDPM", "ETCM", "EPCM", "ESCM", "DRCM", "ROCM", "NLCM", "NMNCM"]}
  ]
}
```

The codes mix freely with MONICA's own names (`date` above) and with your own definitions. To rename a code, or to give a value a code the set doesn't have, add definitions after the set:

```
"library": {"outputs": [
  {"include": "monica:icasa"},
  {"HWAH": {"path": "crop.yield", "description": "harvested yield (DSSAT's code)"}}
]}
```

## Which event a code belongs in

ICASA's last letters say when a value is meant: `...D` daily, `...A` at anthesis, `...M` at maturity, `...X` the season's maximum, `...CM` the season's sum. **In MONICA the event a column is in says it**, so `CWAA` and `CWAM` are the same definition (the tops' dry weight) - it is the event that makes one the weight at anthesis and the other the weight at maturity.

Put each code into its event

MONICA doesn't check where a code is used. `CWAA` in a `daily` event is simply the daily tops weight, and in a period event (`crop`, `from`/`to`) it is averaged over the period. `CWAA` is the tops weight at anthesis only in the `anthesis` event, `CWAM` the one at maturity only in the `maturity` event, and `ETCM` the season's sum only in a period event from sowing to maturity.

| Codes                                                                                            | Put them in                                                                                             | Example                                                                        |
| ------------------------------------------------------------------------------------------------ | ------------------------------------------------------------------------------------------------------- | ------------------------------------------------------------------------------ |
| `...D` codes (`LAID`, `CWAD`, `ETAD`, `SWLD`, ...), `ETO`, `ETP`, `RND`, `RHFD`, `TSSAV`, `TSAV` | `daily` (or a date, an `at` condition)                                                                  | `{"event": "daily", "columns": ["LAID", "CWAD"]}`                              |
| `PDATE`                                                                                          | `Sowing`                                                                                                | `{"event": "Sowing", "columns": ["PDATE"]}`                                    |
| `PLDAE`                                                                                          | `emergence`                                                                                             | `{"event": "emergence", "columns": ["PLDAE"]}`                                 |
| `ADAT`, `CWAA`, `CNAA`                                                                           | `anthesis`                                                                                              | `{"event": "anthesis", "columns": ["ADAT", "CWAA", "CNAA"]}`                   |
| `MDAT`, `CWAM`, `GWAM`, `CNAM`, `GNAM`                                                           | `maturity`                                                                                              | `{"event": "maturity", "columns": ["MDAT", "CWAM", "GWAM"]}`                   |
| `HWAM`                                                                                           | `Harvest` (or `maturity`)                                                                               | `{"event": "Harvest", "columns": ["HWAM"]}`                                    |
| `LAIX`, `RDPM` (the maximum), the `...CM` codes (the sum)                                        | a period from sowing to maturity: `{"from": "Sowing", "to": "maturity"}` (or `crop`, sowing to harvest) | `{"event": {"from": "Sowing", "to": "maturity"}, "columns": ["LAIX", "ETCM"]}` |

The season codes carry their aggregation (`"agg": "MAX"` or `"SUM"`); in an event without a period they are just the day's value.

A period from `Sowing` to `maturity` needs a crop that reaches maturity: for a crop that doesn't (a grass that is cut, a crop harvested before maturity), the period runs on to the next crop's maturity. Use `crop` (sowing to harvest) for such rotations.

Why the codes aren't bound to their events: a user wants `CWAA` in an event of their own, next to other columns (`{"event": "anthesis", "columns": ["date", "crop.stage", "CWAA", "LAID"]}`), and an exercise may define anthesis differently. So the event stays the document's choice, and this table is the rule.

## The codes

The MONICA column is the [readable name](https://zalf-rpm.github.io/monica-documentation/latest/user_guide/configuration/outputs/#the-readable-names); the MONICA 3 name is in parentheses. The definitions are in [`outputs-icasa.jsonc`](https://github.com/zalf-rpm/monica/blob/main/src/monica/io/outputs-icasa.jsonc).

### Dates

| Code  | Meaning                     | MONICA | Event                                                                     |
| ----- | --------------------------- | ------ | ------------------------------------------------------------------------- |
| PDATE | planting date               | `date` | `Sowing`                                                                  |
| PLDAE | emergence date              | `date` | `emergence`                                                               |
| ADAT  | anthesis date               | `date` | `anthesis` (MONICA: the start of stage 5 of a 6-stage crop such as wheat) |
| MDAT  | physiological maturity date | `date` | `maturity` (the start of stage 6)                                         |

### Crop

| Code  | Meaning                            | Unit      | MONICA                                             | Event                   |
| ----- | ---------------------------------- | --------- | -------------------------------------------------- | ----------------------- |
| LAID  | leaf area index                    | m2 m-2    | `crop.lai` (`LAI`)                                 | daily                   |
| LAIX  | maximum LAI of the season          | m2 m-2    | `crop.lai`, MAX                                    | sowing to maturity      |
| CWAD  | tops dry weight                    | kgDM ha-1 | `crop.aboveground_biomass` (`AbBiom`)              | daily                   |
| CWAA  | tops dry weight at anthesis        | kgDM ha-1 | the same                                           | `anthesis`              |
| CWAM  | tops dry weight at maturity        | kgDM ha-1 | the same                                           | `maturity`              |
| GWAD  | grain dry weight                   | kgDM ha-1 | the fruit organ's biomass (`["OrgBiom", "Fruit"]`) | daily                   |
| GWAM  | grain dry weight at maturity       | kgDM ha-1 | the same                                           | `maturity`              |
| HWAM  | harvested yield                    | kgDM ha-1 | `crop.yield` (`Yield`, the primary yield)          | `Harvest` or `maturity` |
| CNAD  | N in the tops                      | kgN ha-1  | `crop.n_aboveground` (`AbBiomN`)                   | daily                   |
| CNAA  | N in the tops at anthesis          | kgN ha-1  | the same                                           | `anthesis`              |
| CNAM  | N in the tops at maturity          | kgN ha-1  | the same                                           | `maturity`              |
| GNAD  | N in the grain                     | kgN ha-1  | `crop.n_fruit` (`GrainN`)                          | daily                   |
| GNAM  | N in the grain at maturity         | kgN ha-1  | the same                                           | `maturity`              |
| RDPD  | root depth                         | m         | `crop.effective_rooting_depth` (`EffRootDep`)      | daily                   |
| RDPM  | maximum root depth of the season   | m         | the same, MAX                                      | sowing to maturity      |
| LIPCD | share of the radiation intercepted | %         | `crop.light_interception` x 100                    | daily                   |

### Water

| Code      | Meaning                                                     | Unit   | MONICA                                                | Event              |
| --------- | ----------------------------------------------------------- | ------ | ----------------------------------------------------- | ------------------ |
| ETO       | reference evapotranspiration                                | mm     | `water.et0` (`ET0`)                                   | daily              |
| EOAD, ETP | potential evapotranspiration                                | mm     | `water.et_potential` (`Pot_ET` = ET0 x Kc)            | daily              |
| EOCM      | ... of the season                                           | mm     | the same, SUM                                         | sowing to maturity |
| ETAD      | actual evapotranspiration                                   | mm     | `water.et_actual` (`Act_ET`)                          | daily              |
| ETCM      | ... of the season                                           | mm     | the same, SUM                                         | sowing to maturity |
| ESAD      | soil evaporation                                            | mm     | `water.evaporation` (`Act_Ev`)                        | daily              |
| ESCM      | ... of the season                                           | mm     | the same, SUM                                         | sowing to maturity |
| EPPAD     | potential transpiration                                     | mm     | `water.transpiration_potential`                       | daily              |
| EPPCM     | ... of the season                                           | mm     | the same, SUM                                         | sowing to maturity |
| EPAD      | actual transpiration                                        | mm     | `water.transpiration` (`Tra`)                         | daily              |
| EPCM      | ... of the season                                           | mm     | the same, SUM                                         | sowing to maturity |
| DRND      | drainage at the profile's bottom                            | mm     | `water.drainage` (the last layer's `PercolationRate`) | daily              |
| DRCM      | ... of the season                                           | mm     | the same, SUM                                         | sowing to maturity |
| ROFD      | surface runoff                                              | mm     | `water.runoff` (`RunOff`)                             | daily              |
| ROCM      | ... of the season                                           | mm     | the same, SUM                                         | sowing to maturity |
| SWWPD     | soil water of the profile                                   | m3 m-3 | `soil.moisture`, the layers' mean                     | daily              |
| SWLD      | soil water per layer (give the layers: `["SWLD", [1, 20]]`) | m3 m-3 | `soil.moisture` (`Mois`)                              | daily              |
| RND, RHFD | net radiation, the day's mean                               | W m-2  | `water.net_radiation` (MJ m-2 d-1) x 1e6 / 86400      | daily              |

### Nitrogen and soil

| Code   | Meaning                                      | Unit     | MONICA                                          | Event              |
| ------ | -------------------------------------------- | -------- | ----------------------------------------------- | ------------------ |
| NIAD   | mineral N (NO3 + NH4) in the profile         | kgN ha-1 | `soil.mineral_n_mass`, summed over 0-1 m        | daily              |
| SNLD   | mineral N per layer (give the layers)        | kgN ha-1 | `soil.mineral_n_mass` (`N` x thickness x 10000) | daily              |
| NLCD   | N leaching                                   | kgN ha-1 | `nitrogen.leaching` (`NLeach`)                  | daily              |
| NLCM   | ... of the season                            | kgN ha-1 | the same, SUM                                   | sowing to maturity |
| NMND   | N mineralization (net)                       | kgN ha-1 | `nitrogen.mineralization` (`NetNmin`)           | daily              |
| NMNCM  | ... of the season                            | kgN ha-1 | the same, SUM                                   | sowing to maturity |
| N2OED  | N2O emission                                 | kgN ha-1 | `nitrogen.n2o` (`N2O`)                          | daily              |
| N2OECM | ... of the season                            | kgN ha-1 | the same, SUM                                   | sowing to maturity |
| NDND   | denitrification                              | kgN ha-1 | `nitrogen.denitrification` (`Denit`)            | daily              |
| NDNCM  | ... of the season                            | kgN ha-1 | the same, SUM                                   | sowing to maturity |
| TSSAV  | soil surface temperature, the day's mean     | °C       | `soil.surface_temperature` (`SurfTemp`)         | daily              |
| TSAV   | soil temperature per layer (give the layers) | °C       | `soil.temperature` (`STemp`)                    | daily              |

## What MONICA does not have

| Codes                                      | Why                                                                                                          |
| ------------------------------------------ | ------------------------------------------------------------------------------------------------------------ |
| LNUM, LnoSM, HnoAM, GWGD, GWGM, GNGD, GNGM | MONICA has no leaf or grain numbers                                                                          |
| TSMX, TSMN, TSSMX, TSSMN                   | the soil temperature is a daily mean                                                                         |
| TGAV, TGMX, TGMN                           | no canopy temperature                                                                                        |
| GHFD, HHFD, LHFD                           | no energy balance; LHFD could be derived from ETAD (x 2.45 MJ kg-1)                                          |
| EPSAD, EPSCM                               | no single potential soil evaporation: MONICA reduces it per layer                                            |
| NIMD, NIMCM                                | only the net mineralization is an output                                                                     |
| ETOS, ETRS                                 | no ASCE standardized reference ETs                                                                           |
| LIPCCM                                     | would need the season's radiation-weighted interception                                                      |
| WAVSSM, NIAVSSM                            | the definitions leave open what is meant; `soil.water_storage` and `soil.mineral_n_mass` are the ingredients |
| SLLT, SLLB                                 | layer depths: from the layer thickness                                                                       |
| GSTZD                                      | the Zadoks stage would need a mapping from MONICA's stages                                                   |

## Choices to know

- **ADAT** is MONICA's anthesis event, the start of stage 5. Compare stage starts with the Zadoks stages of an exercise with the same mapping everywhere (Z65 for anthesis).
- **RDPD/RDPM** use the effective rooting depth; the root front is `crop.rooting_depth`.
- **DRND** is the water leaving the profile's last layer (`water.drainage`); `water.recharge` is the flux at the lower boundary, which differs slightly.
- **NMND** is the net mineralization; ICASA pairs it with immobilization (NIMD), so it may mean the gross one.
- **ETO** is MONICA's ET0: after emergence with the crop's surface resistance, not the FAO-56 grass reference.
- **EOAD/ETP** is ET0 x Kc without the 6.5 mm cap the water balance uses.
- **GWAM vs HWAM**: GWAM is the fruit organ's biomass, HWAM MONICA's primary yield (the yield share of the yield organs).

## Codes that differ between exercises

- **EPAD** is the actual transpiration in the Maricopa, Bushland and ET exercises, but the potential soil evaporation in the Ames exercise. The set follows the first.
- **RHFD** is the Ames exercise's code for the net radiation (RND elsewhere); both are in the set.
- **ETO, ETP** are used for the daily value and the season sum in the ET exercise; the set defines the daily value (the sum: `["ETO", "SUM"]` in a period event).
- The older AgMIP wheat template uses DSSAT-style codes (`L#SM`, `HWAH`, `TDRW`) where ICASA v4.1 has `LnoSM`, `HWAM`, `CWAD` - define them as above if an exercise wants them.
