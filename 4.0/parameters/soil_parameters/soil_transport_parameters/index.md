# Soil transport parameters

These parameters control nitrate diffusion and hydrodynamic dispersion through the soil profile.

They are the set `parameters.soil_transport` of a format 2 document (MONICA 3: `SoilTransportParameters`, usually included from `general/soil-transport.json`). A document that leaves the set out gets MONICA's defaults, which are the values of `general/soil-transport.json` (see [Parameter reference](https://zalf-rpm.github.io/monica-documentation/latest/parameters/overview/index.md)); to change a few, give only those, e.g. `"soil_transport": {...}`, or include the file with an `override`. The examples are the values of `general/soil-transport.json` on the `format2` branch of [monica-parameters](https://github.com/zalf-rpm/monica-parameters/tree/format2).

______________________________________________________________________

## List of soil transport parameters

| Format 2 name                    | Value  | Unit             | Description                                                                                                                                                                   | MONICA 3 name                  | Example (format 2)                           |
| -------------------------------- | ------ | ---------------- | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ------------------------------ | -------------------------------------------- |
| `ad`                             | number | 1 *(guess)*      | Empirical factor (a) used to calculate the moisture-dependent molecular diffusion coefficient according to Kersebaum (1989)                                                   | `AD`                           | `"ad": 0.002`                                |
| `diffusion_coefficient_standard` | number | m2 d-1 *(guess)* | Base diffusion coefficient (D_0) used in the moisture-dependent diffusion calculation                                                                                         | `DiffusionCoefficientStandard` | `"diffusion_coefficient_standard": 0.000214` |
| `dispersion_length`              | number | m *(guess)*      | Longitudinal dispersivity used to calculate hydrodynamic dispersion from pore-water velocity                                                                                  | `DispersionLength`             | `"dispersion_length": 0.049`                 |
| -                                |        | kg N ha-1 yr-1   | **Not read by MONICA.** Annual atmospheric nitrogen deposition. MONICA reads the deposition from the site, `site.n_deposition` (MONICA 3: `NDeposition` in `SiteParameters`). | `NDeposition`                  | `"x-NDeposition": 0`                         |

Note

These parameters are set globally for the entire soil profile. The nitrogen deposition is a site parameter, `site.n_deposition` [kgN ha-1 y-1]; the `NDeposition` of `soil-transport.json` was never read (the `format2` branch keeps it as `x-NDeposition`).

Units

A number is in the unit shown. `[value, "unit"]` gives another unit, which MONICA 4 converts if it fits (an error if it doesn't); a unit marked *(guess)* is not documented in the code, MONICA accepts only that unit for it. MONICA 3 ignored the unit string.

______________________________________________________________________

## Example: `general/soil-transport.json`

```
{"ad": 0.002, "diffusion_coefficient_standard": 0.000214, "dispersion_length": 0.049, "x-NDeposition": 0}
```
