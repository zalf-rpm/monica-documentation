# Soil temperature parameters

These parameters control MONICA's own soil temperature model: the initialization of the soil temperature profile and the calculation of soil thermal conductivity and volumetric heat capacity. (A soil temperature module from Crop2ML, see [Modules](https://zalf-rpm.github.io/monica-documentation/latest/user_guide/configuration/modules/index.md), has its own parameters.)

They are the set `parameters.soil_temperature` of a format 2 document (MONICA 3: `SoilTemperatureParameters`, usually included from `general/soil-temperature.json`). A document that leaves the set out gets MONICA's defaults, which are the values of `general/soil-temperature.json` (see [Parameter reference](https://zalf-rpm.github.io/monica-documentation/latest/parameters/overview/index.md)); to change a few, give only those, e.g. `"soil_temperature": {...}`, or include the file with an `override`. The examples are the values of `general/soil-temperature.json` on the `format2` branch of [monica-parameters](https://github.com/zalf-rpm/monica-parameters/tree/format2).

______________________________________________________________________

## List of soil temperature parameters

| Format 2 name                   | Value  | Unit        | Description                                                                                                                                                                                                                                                     | MONICA 3 name                            | Example (format 2)                                   |
| ------------------------------- | ------ | ----------- | --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ---------------------------------------- | ---------------------------------------------------- |
| `base_temperature`              | number | °C          | Temperature used to initialize the deepest model layer. Together with `initial_surface_temperature`, it defines the initial temperature profile through the soil.                                                                                               | `BaseTemperature`                        | `"base_temperature": 9.5`                            |
| `initial_surface_temperature`   | number | °C          | Initial soil-surface temperature. The model interpolates between this value and `base_temperature` to initialize the temperature of the soil layers.                                                                                                            | `InitialSurfaceTemperature`              | `"initial_surface_temperature": 10`                  |
| `air_density`                   | number | kg m-3      | Air density used when calculating the volumetric heat capacity of air-filled pore space                                                                                                                                                                         | `DensityAir`, `density_air`              | `"air_density": [1.25, "kg/m3"]`                     |
| `specific_heat_capacity_air`    | number | J kg-1 K-1  | Specific heat capacity of air used in the soil heat-capacity calculation                                                                                                                                                                                        | `SpecificHeatCapacityAir`                | `"specific_heat_capacity_air": [1005, "J/(kg*K)"]`   |
| `humus_density`                 | number | kg m-3      | Density assigned to the soil organic matter fraction for the heat-capacity calculation                                                                                                                                                                          | `DensityHumus`, `density_humus`          | `"humus_density": [1300, "kg/m3"]`                   |
| `specific_heat_capacity_humus`  | number | J kg-1 K-1  | Specific heat capacity assigned to the soil organic matter fraction                                                                                                                                                                                             | `SpecificHeatCapacityHumus`              | `"specific_heat_capacity_humus": [1920, "J/(kg*K)"]` |
| `water_density`                 | number | kg m-3      | Density of water used in heat capacity calculations                                                                                                                                                                                                             | `DensityWater`, `density_water`          | `"water_density": [1000, "kg/m3"]`                   |
| `specific_heat_capacity_water`  | number | J kg-1 K-1  | Specific heat capacity of water                                                                                                                                                                                                                                 | `SpecificHeatCapacityWater`              | `"specific_heat_capacity_water": [4192, "J/(kg*K)"]` |
| `quartz_density`                | number | kg m-3      | Density assigned to the mineral soil fraction in the heat-capacity calculation                                                                                                                                                                                  | `QuartzRawDensity`, `quartz_raw_density` | `"quartz_density": [2650, "kg/m3"]`                  |
| `specific_heat_capacity_quartz` | number | J kg-1 K-1  | Specific heat capacity assigned to the mineral soil fraction                                                                                                                                                                                                    | `SpecificHeatCapacityQuartz`             | `"specific_heat_capacity_quartz": [750, "J/(kg*K)"]` |
| `n_tau`                         | number | 1 *(guess)* | Empirical scaling factor applied to the effective volume and heat storage of the temperature layers. It influences how quickly soil temperatures respond to surface-temperature changes.                                                                        | `NTau`                                   | `"n_tau": 0.65`                                      |
| `soil_albedo`                   | number | 0-1         | Nominal fraction of incoming solar radiation reflected by the soil surface. A value of `0` represents complete absorption and `1` complete reflection. *This parameter is parsed and serialized but is not currently used by the soil-temperature calculation.* | `SoilAlbedo`                             | `"soil_albedo": 0.7`                                 |
| `soil_moisture`                 | number | m3 m-3      | Constant volumetric soil-water content used when calculating thermal conductivity and heat capacity. The soil-temperature module does not currently use the dynamically simulated water content of individual soil layers for these calculations.               | `SoilMoisture`                           | `"soil_moisture": 0.25`                              |

Units

A number is in the unit shown. `[value, "unit"]` gives another unit, which MONICA 4 converts if it fits (an error if it doesn't); a unit marked *(guess)* is not documented in the code, MONICA accepts only that unit for it. MONICA 3 ignored the unit string.

______________________________________________________________________

## Example: `general/soil-temperature.json`

```
{
  "base_temperature": 9.5,
  "initial_surface_temperature": 10,
  "air_density": [1.25, "kg/m3"],
  "specific_heat_capacity_air": [1005, "J/(kg*K)"],
  "humus_density": [1300, "kg/m3"],
  "specific_heat_capacity_humus": [1920, "J/(kg*K)"],
  "water_density": [1000, "kg/m3"],
  "specific_heat_capacity_water": [4192, "J/(kg*K)"],
  "quartz_density": [2650, "kg/m3"],
  "specific_heat_capacity_quartz": [750, "J/(kg*K)"],
  "n_tau": 0.65,
  "soil_albedo": 0.7,
  "soil_moisture": 0.25
}
```
