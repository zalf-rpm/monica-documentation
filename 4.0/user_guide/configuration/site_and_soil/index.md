# Site and soil

The `site` section describes the place: its location, its soil profile, how MONICA divides the soil into layers, and measured groundwater levels.

```
"site": {
  "latitude": 52.8,
  "slope": 0,
  "elevation": [50, "m"],
  "n_deposition": [30, "kgN ha-1 y-1"],
  "layer_thickness": [0.1, "m"],
  "number_of_layers": 20,
  "soil_profile": [
    {"thickness": [30, "cm"], "ka5_texture_class": "Sl2", "organic_carbon": [0.8, "%"], "raw_density": [1446, "kg m-3"]},
    {"thickness": [10, "cm"], "ka5_texture_class": "Sl2", "organic_carbon": [0.15, "%"], "raw_density": [1446, "kg m-3"]},
    {"thickness": [160, "cm"], "ka5_texture_class": "Sl2", "organic_carbon": [0.05, "%"], "raw_density": [1446, "kg m-3"]}
  ]
}
```

______________________________________________________________________

## Site parameters

| Key                                                    | Unit         | Default          | Description                                                                                                    |
| ------------------------------------------------------ | ------------ | ---------------- | -------------------------------------------------------------------------------------------------------------- |
| `latitude`                                             | °            | `52.5`           | geographic latitude (day length, radiation)                                                                    |
| `slope`                                                | m m-1        | `0.01`           | surface slope (surface runoff)                                                                                 |
| `elevation`                                            | m            | `50`             | height above sea level (air pressure)                                                                          |
| `n_deposition`                                         | kgN ha-1 y-1 | `30`             | annual atmospheric nitrogen deposition                                                                         |
| `layer_thickness`                                      | m            | `0.1`            | the thickness of MONICA's soil layers                                                                          |
| `number_of_layers`                                     |              | `20`             | the number of soil layers                                                                                      |
| `soil_profile`                                         |              |                  | the soil horizons, see [below](#the-soil-profile)                                                              |
| `pwp_fc_sat_function`                                  |              | `"Wessolek2009"` | how missing field capacity, wilting point and pore volume are calculated, see [below](#pedotransfer-functions) |
| `impenetrable_layer_depth`                             | m            | `-1` (none)      | depth below which roots can't grow; limits the crop's maximum rooting depth                                    |
| `max_effective_rooting_depth`                          | m            | `2`              | the deepest the roots grow and take up water                                                                   |
| `groundwater_information`                              |              |                  | measured groundwater depths, see [below](#measured-groundwater-depths)                                         |
| `kc_factor_before_emergence`                           |              | `0.4`            | the crop coefficient between sowing and emergence                                                              |
| `soil_specific_humus_balance_correction`               | Heq ha-1     | `0`              | for the humus balance outputs                                                                                  |
| `groundwater_depth`, `soil_cn_ratio`, `drainage_coeff` |              |                  | read, but not used by the model                                                                                |

The annual course of the groundwater table is set by the [environment parameters](https://zalf-rpm.github.io/monica-documentation/latest/user_guide/configuration/parameters/#environment) `min_groundwater_depth`, `max_groundwater_depth` and `min_groundwater_depth_month`.

______________________________________________________________________

## The soil layers

MONICA simulates the soil as `number_of_layers` layers of equal thickness, `layer_thickness`: by default 20 layers of 0.1 m, 2 m in total. Thinner layers resolve the topsoil better:

```
"layer_thickness": [5, "cm"],
"number_of_layers": 40
```

One place for the layers

In MONICA 3, `sim.json` and `site.json` each had their own `LayerThickness` and `NumberOfLayers`, and nothing kept them equal. In format 2 they are only in `site`. When MONICA 4 runs MONICA 3 files that set them differently in both places, the site's values are used, with a warning.

MONICA 4 evaluates depths in meters wherever MONICA 3 counted layers (the evaporation depth, the depth of the capillary rise, the oxygen deficiency zone, the water uptake), so other layer thicknesses than 10 cm work. Results with thinner layers still differ somewhat from those with 10 cm layers, because some processes respond to the resolution; check your results when you change the layer thickness.

______________________________________________________________________

## The soil profile

`soil_profile` is a list of soil horizons, from the top down. MONICA cuts them into its layers:

1. A horizon becomes `round(thickness / layer_thickness)` layers, each with the horizon's properties. Horizon boundaries should therefore be multiples of `layer_thickness`.
1. A horizon without `thickness` is one layer.
1. The last horizon is repeated down to `number_of_layers`; its `thickness` doesn't limit it. Horizons below the last layer are ignored.

### What a horizon needs

- the texture: `ka5_texture_class`, or both `sand` and `clay`;
- the density: `raw_density` or `bulk_density`;
- the organic matter: `organic_carbon` or `organic_matter`.

Field capacity, permanent wilting point and pore volume are calculated from these by the [pedotransfer function](#pedotransfer-functions) unless they are given.

### Horizon parameters

| Key                       | Unit    | Default                      | Description                                                                                |
| ------------------------- | ------- | ---------------------------- | ------------------------------------------------------------------------------------------ |
| `thickness`               | m       | `layer_thickness`            | the horizon's thickness                                                                    |
| `ka5_texture_class`       |         | from `sand`, `clay`          | the texture class of the German soil survey (KA5), e.g. `"Sl2"`, `"Ls3"`, `"Ss"`; any case |
| `sand`                    | kg kg-1 | from `ka5_texture_class`     | sand content                                                                               |
| `clay`                    | kg kg-1 | from `ka5_texture_class`     | clay content (silt is `1 - sand - clay`)                                                   |
| `stone_content`           | m3 m-3  | `0`                          | stones; at most `0.8` is used                                                              |
| `raw_density`             | kg m-3  | from `bulk_density` and clay |                                                                                            |
| `bulk_density`            | kg m-3  | from `raw_density` and clay  |                                                                                            |
| `organic_carbon`          | kg kg-1 | from `organic_matter`        | soil organic carbon - a fraction: `0.008` or `[0.8, "%"]`                                  |
| `organic_matter`          | kg kg-1 | from `organic_carbon`        |                                                                                            |
| `field_capacity`          | m3 m-3  | calculated                   |                                                                                            |
| `permanent_wilting_point` | m3 m-3  | calculated                   |                                                                                            |
| `pore_volume`             | m3 m-3  | calculated                   | the water content at saturation                                                            |
| `lambda`                  |         | from sand and clay           | soil water conductivity coefficient                                                        |
| `ph`                      |         | `6.9`                        | valid: 0-14                                                                                |
| `cn_ratio`                |         | `10`                         | soil C/N ratio                                                                             |
| `nh4`                     | kgN m-3 | `0.0005`                     | initial ammonium                                                                           |
| `no3`                     | kgN m-3 | `0.005`                      | initial nitrate                                                                            |
| `initial_moisture_of_fc`  |         | `1`                          | the initial soil moisture as a fraction of field capacity                                  |

Organic carbon is a fraction

MONICA 3's `SoilOrganicCarbon` was in percent (`0.8` meant 0.8 %). Format 2's `organic_carbon` is a fraction like every share: write `0.008` or `[0.8, "%"]`. The converter (`monica-run convert`) writes `[0.8, "%"]` for you. The same holds for `initial_moisture_of_fc` (MONICA 3: `SoilMoisturePercentFC`, in percent).

MONICA keeps field capacity, wilting point and pore volume above a minimum (0.05, 0.01 and 0.10), with a warning, so the water transport stays stable.

Horizons given in different ways

```
"layer_thickness": [5, "cm"],
"number_of_layers": 40,
"pwp_fc_sat_function": "VanGenuchtenToth",
"soil_profile": [
  // sand and clay instead of a texture class, bulk density in g cm-3
  {"thickness": [30, "cm"], "sand": 0.6, "clay": 0.08, "bulk_density": [1.5, "g cm-3"],
   "organic_carbon": 0.012, "ph": 6.5, "stone_content": 0.02},
  // shares in percent
  {"thickness": [70, "cm"], "sand": [55, "%"], "clay": [12, "%"], "bulk_density": 1550,
   "organic_carbon": [0.3, "%"]},
  // measured hydraulic properties; the last horizon fills the profile to 2 m
  {"ka5_texture_class": "Ss", "raw_density": 1600, "organic_carbon": 0.001,
   "field_capacity": 0.12, "permanent_wilting_point": 0.04, "pore_volume": 0.38}
]
```

______________________________________________________________________

## Pedotransfer functions

`pwp_fc_sat_function` selects how missing field capacity, permanent wilting point and pore volume are calculated:

| Value                                       | Method                                                                  |
| ------------------------------------------- | ----------------------------------------------------------------------- |
| `"Wessolek2009"` (default)                  | from the KA5 texture class, density and organic matter (the KA5 tables) |
| `"VanGenuchten"`, `"VanGenuchtenVereecken"` | Van Genuchten parameters after Vereecken                                |
| `"VanGenuchtenToth"`                        | Van Genuchten parameters after Tóth                                     |
| `"Toth"`                                    | Tóth                                                                    |

Values that a horizon gives are not recalculated.

The KA5 tables (`SoilCharacteristicData.json`, `SoilCharacteristicModifier.json`, `CapillaryRiseRates.json`) are built into MONICA 4. A file of the same name in `${MONICA_PARAMETERS}/soil/` is used instead.

______________________________________________________________________

## Measured groundwater depths

Measured groundwater depths replace the annual course of the environment parameters on the days they are given:

```
"groundwater_information": {
  "depths": {"1991-05-01": 1.8, "1991-05-02": 1.7}
}
```

The keys are dates, the values depths below the surface in m. (MONICA 3: `groundwaterInformationAvailable` and `groundwaterInfo`.)

______________________________________________________________________

## Soil profiles from a service

In a server request, `soil_profile` may also name a Cap'n Proto soil service instead of listing the horizons: `"soil_profile": "capnp://host:port"`. See [MONICA servers](https://zalf-rpm.github.io/monica-documentation/latest/user_guide/advanced/monica_server/index.md).
