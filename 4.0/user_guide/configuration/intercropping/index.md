# Intercropping

Research extension

Intercropping is a **research extension** of MONICA: an addition for scientific studies that works as described and is tested, but is **not part of MONICA's core model** and covers only some of the processes involved. Here: the competition for **light** and a coupling of the **soil water**. Everything else - nitrogen, the roots, the soil's carbon, the microclimate - is simulated for each crop as if it grew alone (see [what is not simulated](#what-is-simulated-and-what-is-not)). Use it when these limits fit your question, and state them with the results.

Two crops on one field at the same time, e.g. soybean sown into winter wheat in April (*relay intercropping*). The taller crop shades the smaller one, and both can take their water from the same soil. MONICA simulates each crop with a model of its own; the two models exchange what the other one needs once a day. The light competition follows Yu et al. (2024): *Modelling crop yield in a wheat-soybean relay intercropping system: A simple routine in capturing competition for light*, Eur. J. Agron., [doi:10.1016/j.eja.2023.127067](https://doi.org/10.1016/j.eja.2023.127067).

______________________________________________________________________

## What is simulated and what is not

| Process                                     | Simulated                                                                                                                                                                                    |
| ------------------------------------------- | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| **Light**                                   | yes: the taller crop's upper part takes the light first, its lower part shares the rest with the smaller crop, by the crops' heights, LAIs and the extinction coefficients `k_t`, `k_s`      |
| **Crop height**                             | yes: while the other crop is taller, the smaller crop's maximum height is reduced (`use_intercropping`, `ph_reduction`)                                                                      |
| **Soil water**                              | optionally: one soil for both crops (`use_sequential_water_use`, or `use_shared_water_use`, [below](#the-soil-water))                                                                        |
| **Nitrogen**                                | no: each crop has a soil N of its own. There is no competition for N, the fertilizer of one crop's worksteps reaches only that crop, and the N a legume fixes doesn't benefit the other crop |
| **Roots**                                   | no spatial competition: each crop roots as if alone; with shared water use the crops only compete for the water in each layer                                                                |
| **Stand geometry**                          | no rows, strips or shares of the field: each crop is a full stand at its own `plant_density`                                                                                                 |
| **Soil carbon, residues, soil temperature** | no: each crop's soil turns over its own residues and has its own temperature; the shading of the soil surface by the other crop isn't taken into account                                     |
| **More than two crops**                     | no: one intercrop                                                                                                                                                                            |

Each crop's soil outputs (N, carbon, temperature) are therefore those of its own soil, not of a common one.

______________________________________________________________________

## The document

The document's crop is the first one: its `rotation` (or `rotations`) and its `output`. `intercrops` lists the crop grown together with it, with its own rotation and output:

```
{
  "format": "monica/2",
  "climate": {...},
  "site": {...},
  "parameters": {
    "crop_module": {
      "intercropping": {
        "use_intercropping": true,          // the smaller crop's maximum height reduced
        "use_sequential_water_use": true,   // one soil (below)
        "k_t": 0.8,                         // the taller crop's light extinction coefficient - required
        "k_s": 0.6                          // the smaller crop's - required
      }
    }
  },

  // the first crop: winter wheat
  "rotation": [
    {"worksteps": [
      {"date": "0000-09-23", "type": "Sowing", "crop": "WW"},
      {"date": "0001-07-27", "type": "Harvest"}
    ]}
  ],
  "output": {"file": "wheat.csv", "events": [...]},

  // the crop grown together with it: soybean, sown into the wheat in April
  "intercrops": [
    {
      "rotation": [
        {"worksteps": [
          {"date": "0001-04-15", "type": "Sowing", "crop": "SOY"},
          {"date": "0001-10-15", "type": "Harvest"}
        ]}
      ],
      "output": {"file": "soybean.csv", "events": [...]}
    }
  ]
}
```

- Both crops share the climate, the site and the parameters; the library holds the crops of both.
- The intercrop has `rotation` or `rotations` and `output`, like the document. Its dates work as in any rotation (see [Library, rotations and worksteps](https://zalf-rpm.github.io/monica-documentation/latest/user_guide/configuration/rotations_and_worksteps/index.md)); here the intercrop's first cultivation method starts with the simulation, so `0001-04-15` is in the wheat's first spring.
- Each crop's output goes where its `output` section says. `monica-run -o FILE` sets the first crop's file.

A complete example, the MONICA 3 example `sim-min-ic` in format 2: [`docs/format2/intercropping.jsonc`](https://github.com/zalf-rpm/monica/blob/main/docs/format2/intercropping.jsonc) in MONICA's repository.

`k_t` and `k_s` are required

The extinction coefficients have no default: they depend on the two crops. Without them (or with 0) MONICA stops with an error. Yu et al. (2024) give `k_t: 0.8`, `k_s: 0.6` for winter wheat with soybean; for other crop pairs they have to be determined.

______________________________________________________________________

## The parameters

`parameters.crop_module.intercropping`, the same for both crops:

| Key                        | Default    | Description                                                                                                                                                                                                                                                                    |
| -------------------------- | ---------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ |
| `k_t`, `k_s`               | none       | the light extinction coefficients of the taller and the smaller crop; required (> 0)                                                                                                                                                                                           |
| `use_intercropping`        | `false`    | the smaller crop's maximum height is reduced by `ph_reduction` while the other crop is taller                                                                                                                                                                                  |
| `ph_reduction`             | `0.5`      | (0-1) sets the lower part of the taller crop's canopy that shares the light with the smaller crop: `ph_reduction` × (smaller height / taller height) of its LAI; with `use_intercropping` also the smaller crop's reduced maximum height (its maximum height × `ph_reduction`) |
| `use_auto_ph_reduction`    | `true`     | `ph_reduction` is computed from the first crop's development (its temperature sums) when the second crop is sown                                                                                                                                                               |
| `dvs_ph_reduction`         | `5.791262` | a parameter of that computation                                                                                                                                                                                                                                                |
| `use_sequential_water_use` | `false`    | one soil, MONICA 3's way ([below](#the-soil-water))                                                                                                                                                                                                                            |
| `use_two_way_sync`         | `true`     | with `use_sequential_water_use`: the first crop also takes over the second one's soil moisture, the next morning                                                                                                                                                               |
| `use_shared_water_use`     | `false`    | one water balance for both crops (MONICA 4 only, [below](#the-soil-water)); takes precedence over `use_sequential_water_use`                                                                                                                                                   |

All keys: [format 2 reference](https://zalf-rpm.github.io/monica-documentation/latest/parameters/format2_reference/#intercropping).

______________________________________________________________________

## The soil water

Without a water option each crop has a soil of its own, with all the rain: the crops compete for light only.

**`use_sequential_water_use`** - MONICA 3's coupling. The first crop's soil gets the rain; the second crop gets no rain and takes over the first one's soil moisture each day, and with `use_two_way_sync` the first one takes over the second one's the next morning. The soil's water processes - percolation and soil evaporation - thus run twice a day on the same water: over the 7 years of the example, the evapotranspiration adds up to 3624 mm for 3502 mm of rain, and the groundwater recharge to 8 mm. Use it to reproduce MONICA 3's results.

**`use_shared_water_use`** - MONICA 4 only, off by default. One water balance for both crops: both start the day with the same soil moisture and compute their transpiration from it; the first crop's soil moisture step takes both crops' water uptake from each layer (if together they want more than there is, both are cut by the same factor) and runs percolation and evaporation once. The second crop takes over the result. In the example: 3257 mm evapotranspiration and 344 mm recharge. Limits: interception and soil evaporation are computed with the first crop's canopy, and irrigation in the second crop's worksteps is lost (irrigate in the first crop's).

The two choices change the results a lot where water is short: in the example the soybean almost fails in four of six seasons with the sequential water use, and yields 0.1 to 3.2 t ha-1 with the shared one.

______________________________________________________________________

## MONICA 3 files and servers

MONICA 3's intercropping files run as they are: `crop.json`'s `cropRotation2`/`cropRotations2` and `sim.json`'s `output.events2` and `output.file-name2` become the intercrop - as in MONICA 3 only with `CropParameters.intercropping.is_intercropping` `true`. `monica-run convert` writes them as `intercrops`.

The servers (`monica-zmq-server`, `monica-capnp-server`, `monica-capnp-fbp-component`) reply to a request with intercrops with both crops' outputs, `{"1": <the first crop's output>, "2": <the intercrop's>}` - the reply of MONICA 3's ZeroMQ server. Without intercrops the reply is the one output, as before ([MONICA servers](https://zalf-rpm.github.io/monica-documentation/latest/user_guide/advanced/monica_server/index.md)).

______________________________________________________________________

## Compared with MONICA 3

MONICA 4 runs the two crops as two ordinary simulations in parallel that meet once a day, where MONICA 3 stepped them one after the other. The results are close to MONICA 3's, not identical: in the example winter wheat's yields are within 3 % in every season, soybean's mostly within 10 %. The differences:

- **The same day.** In MONICA 3 the first crop saw the second one's height and LAI of the day before; in MONICA 4 both see the other one's of the same day.
- **The harvest day.** In MONICA 3 the second crop was still shaded on the day the first one was harvested; in MONICA 4 the harvested crop is gone that day.
- **The morning moisture.** MONICA 3 gave the second crop the first one's soil moisture before its whole day; MONICA 4 after the exchange, so the second crop's oxygen deficiency and emergence see the moisture of the morning.
- **Equal heights.** MONICA 3 took both crops for the taller one; MONICA 4 takes the second crop for the smaller one.
