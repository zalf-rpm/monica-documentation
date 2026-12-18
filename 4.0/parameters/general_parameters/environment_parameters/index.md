# Environment parameters

The environment parameters define environmental conditions used by MONICA: atmospheric gas concentrations, groundwater dynamics, surface albedo, wind measurement height, nitrate leaching depth, and the numerical time step factor used by several soil process modules.

They are the set `parameters.environment` of a format 2 document (MONICA 3: `EnvironmentParameters` in `site.json`, usually included from `general/environment.json`). A document that leaves the set out gets MONICA's defaults, which are the values of `general/environment.json` (see [Parameter reference](https://zalf-rpm.github.io/monica-documentation/latest/parameters/overview/index.md)). The examples are the values of that file on the `format2` branch of [monica-parameters](https://github.com/zalf-rpm/monica-parameters/tree/format2).

______________________________________________________________________

## List of environment parameters

| Format 2 name                 | Value                                                        | Unit | Description                                                                                                                                                                                                                                                                             | MONICA 3 name                         | Example (format 2)                 |
| ----------------------------- | ------------------------------------------------------------ | ---- | --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ------------------------------------- | ---------------------------------- |
| `albedo`                      | number                                                       | 0-1  | Fraction of incoming shortwave radiation reflected by the surface. The physically meaningful range is `0` (fully absorbed) to `1` (fully reflected).                                                                                                                                    | `Albedo`                              | `"albedo": 0.23`                   |
| `rcp`                         | the RCP: `85`, `8.5`, `"rcp85"` (19, 26, 34, 45, 60, 70, 85) |      | Representative Concentration Pathway used to estimate atmospheric CO2 when neither climate data, a year-specific value, nor a positive fixed concentration is available. Supported scenarios are `rcp19`, `rcp26`, `rcp34`, `rcp45`, `rcp60`, `rcp70`, and `rcp85`.                     |                                       | `"rcp": "rcp85"`                   |
| `atmospheric_co2`             | number                                                       | ppm  | Fixed atmospheric CO2 concentration. Used when climate data contain no CO2 value and `atmospheric_co2_by_year` contains no entry for the current year. Set to `0` to enable RCP-based calculation.                                                                                      | `AtmosphericCO2`                      | `"atmospheric_co2": 0`             |
| `atmospheric_co2_by_year`     | `{"year": ppm, ...}`                                         | ppm  | Mapping from calendar years to atmospheric CO2 concentrations. Year-specific values take precedence over `atmospheric_co2` and the RCP calculation, but not over CO2 supplied by climate data.                                                                                          | `AtmosphericCO2s`, `atmospheric_co2s` | `"atmospheric_co2_by_year": {}`    |
| `atmospheric_o3`              | number                                                       | ppb  | Fixed atmospheric ozone concentration. Used when climate data contain no ozone value and `atmospheric_o3_by_year` contain no entry for the current year.                                                                                                                                | `AtmosphericO3`                       |                                    |
| `atmospheric_o3_by_year`      | `{"year": ppb, ...}`                                         | ppb  | Mapping from calendar years to atmospheric ozone concentrations. Year-specific values take precedence over `atmospheric_o3`, but not over ozone supplied by climate data.                                                                                                               | `AtmosphericO3s`, `atmospheric_o3s`   |                                    |
| `leaching_depth`              | number                                                       | m    | Soil depth used to evaluate nitrate leaching and the associated lower-boundary water flux. It should be consistent with the depth and layer structure of the simulated soil profile.                                                                                                    | `LeachingDepth`                       | `"leaching_depth": 1.6`            |
| `max_groundwater_depth`       | number                                                       | m    | Maximum annual groundwater depth below the soil surface. This is the deepest position of the groundwater table and should normally be greater than or equal to `min_groundwater_depth`.                                                                                                 | `MaxGroundwaterDepth`                 | `"max_groundwater_depth": 18`      |
| `min_groundwater_depth`       | number                                                       | m    | Minimum annual groundwater depth below the soil surface. This is the shallowest position of the groundwater table and is reached approximately during `min_groundwater_depth_month`.                                                                                                    | `MinGroundwaterDepth`                 | `"min_groundwater_depth": 20`      |
| `min_groundwater_depth_month` | whole number                                                 |      | Month during which the seasonal groundwater curve approximately reaches `min_groundwater_depth`. Use values from `1` to `12`.                                                                                                                                                           | `MinGroundwaterDepthMonth`            | `"min_groundwater_depth_month": 3` |
| `wind_speed_height`           | number                                                       | m    | Height at which the input wind speed was measured. MONICA uses this value when converting wind speed for evapotranspiration calculations.                                                                                                                                               | `WindSpeedHeight`                     | `"wind_speed_height": 2`           |
| `time_step`                   | number                                                       | d    | Numerical time-step factor used by several soil processes calculations, including soil temperature, soil moisture and frost, and nitrate transport. Use `1` with standard daily climate data. *Note: This parameter does not change the calendar interval of the main simulation loop.* | `timeStep`                            | `"time_step": 1`                   |

______________________________________________________________________

## Atmospheric CO2 selection

For every simulation date, MONICA selects atmospheric CO2 using the following precedence:

1. CO2 supplied directly by the climate data.
1. The value in `atmospheric_co2_by_year` for the current calendar year.
1. An RCP-derived concentration when the fixed `atmospheric_co2` value does not enable a fixed concentration.
1. The fixed value in `atmospheric_co2`.

For normal configurations, set `atmospheric_co2` to:

- a realistic positive concentration, such as `400`, to use a fixed value,
- or `0` to enable RCP-based calculation.

______________________________________________________________________

### Example

```
"environment": {
  "rcp": "rcp45",
  "atmospheric_co2": 0,
  "atmospheric_co2_by_year": {
    "2020": 412,
    "2021": 414
  }
}
```

In this example:

- Climate data CO2 takes precedence whenever it is present.
- `412 ppm` is used in 2020 when climate data CO2 is absent.
- `414 ppm` is used in 2021 when climate data CO2 is absent.
- For other years, MONICA calculates CO2 from the `rcp45` trajectory.

______________________________________________________________________

## Atmospheric ozone selection

MONICA selects atmospheric ozone using the following precedence:

1. Ozone supplied directly by the climate data.
1. The value in `atmospheric_o3_by_year` for the current calendar year.
1. The fixed value in `atmospheric_o3`.

Unlike CO2, atmospheric ozone is not calculated from the selected RCP scenario.

______________________________________________________________________

## Groundwater dynamics

For each simulation date, MONICA first checks whether measured groundwater information is available for that exact date. Measured groundwater information is configured separately, as `site.groundwater_information`. When a measured value is available, MONICA uses it. Otherwise, it calculates groundwater depth from an annual sinusoidal curve defined by:

- `max_groundwater_depth`
- `min_groundwater_depth`
- `min_groundwater_depth_month`

`min_groundwater_depth_month` specifies approximately when the curve reaches `min_groundwater_depth`, the shallowest groundwater position. The curve reaches `max_groundwater_depth`, the deepest position, approximately six months later. `max_groundwater_depth` should therefore normally be greater than or equal to `min_groundwater_depth`.

Groundwater depth terminology

Groundwater depth is measured downward from the soil surface. A larger numerical value therefore represents a deeper groundwater table.

For example:

```
{
    "max_groundwater_depth": 1.0,
    "min_groundwater_depth": 0.5,
    "min_groundwater_depth_month": 3
}
```

The calculated groundwater depth is approximately `0.5 m` in March and approximately `1.0 m` six months later.

______________________________________________________________________

## Example: `general/environment.json`

```
{
  "albedo": 0.23,
  "rcp": "rcp85",
  "atmospheric_co2": 0,
  "x-0 means MONICA will calculate CO2 automatically, else use this value for whole simulation, unless more exact data are available": "",
  "atmospheric_co2_by_year": {},
  "x-year -> CO2-value pairs for yearly CO2 values": "",
  "leaching_depth": 1.6,
  "max_groundwater_depth": 18,
  "min_groundwater_depth": 20,
  "min_groundwater_depth_month": 3,
  "wind_speed_height": 2,
  "time_step": 1
}
```

The `x-...` keys are the explanations of the MONICA 3 file, kept by the converter; MONICA ignores keys that start with `x-`.

Note

In this file the groundwater is far below the soil profile (18–20 m), so it has no effect. Its `max_groundwater_depth` (18 m) is smaller than its `min_groundwater_depth` (20 m), the reverse of the usual order.
