# Converting from MONICA 3

MONICA 4 runs MONICA 3's files unchanged:

```
monica-run sim.json        # with its crop.json and site.json
```

It reads `sim.json`, `crop.json` and `site.json`, converts them into a format 2 document in memory, and runs that. The results are the same as from the converted document. The servers accept MONICA 3's requests (`"type": "Env"`) in the same way (see [MONICA servers](https://zalf-rpm.github.io/monica-documentation/latest/user_guide/advanced/monica_server/index.md)).

The MONICA 3 formats are documented in the [MONICA 3 documentation](https://zalf-rpm.github.io/monica-documentation/3.7/).

______________________________________________________________________

## Converting the files: `convert`

```
monica-run convert sim.json sim.jsonc
monica-run sim.jsonc
```

`monica-run convert` writes `sim.json` with its `crop.json` and `site.json` as one format 2 document, and runs nothing. Running the result gives the same output as the original files.

What the converter does:

- renames every key to its format 2 name and moves it to its section (the table [below](#where-the-keys-of-monica-3-went));
- turns `["include-from-file", "path"]` into `{"include": "path"}` and the `"="` key into `override`;
- moves the crops of `crop.json` into `library.crops` and replaces `["ref", "crops", "WW"]` by the id `"WW"`; the same for fertilizers;
- writes values as MONICA 3 read them: percent values of shares as `[80, "%"]`, units it ignored as the parameter's unit (with a warning when the old unit said something else), texts with numbers as numbers;
- keeps the `__` comments of `sim.json` as `//` comments, and keys MONICA never read as `x-...` keys, with a warning (switched-off keys such as `"_key"` or `"1 key"` too);
- rewrites the paths (climate files, output file) so they are relative to the new document;
- keeps MONICA 3's output names (`Yield`, `Mois`, ...) and switches them on with `"library": {"outputs": {"include": "monica:monica3"}}`: in format 2 they are a set to include, next to the readable names (`crop.yield`, `soil.moisture`, ...), see [Outputs](https://zalf-rpm.github.io/monica-documentation/latest/user_guide/configuration/outputs/#monica-3s-names-monicamonica3).

______________________________________________________________________

## The resolved document: `resolve`

```
monica-run resolve sim.json resolved.jsonc     # or a format 2 document
monica-run resolved.jsonc
```

writes the document MONICA actually runs, and runs nothing:

- every include read, every `override` applied, library ids replaced by their entries;
- the defaults of the output filled in;
- the new names, values in MONICA's units, the keys in the files' order;
- the climate files' and the output file's absolute paths, so it runs from any directory.

It doesn't contain the climate data. Library entries that no rotation uses are left out. A script can change this file and run it again; the results are the same as from the original files.

`monica-run resolve` also turns a MONICA 3 server request saved as a file into a format 2 request.

______________________________________________________________________

## Converting parameter files: `convert-parameters`

```
monica-run convert-parameters path/to/monica-parameters-copy
```

converts the parameter files of a monica-parameters directory **in place** into format 2's names: `crops/`, `crop-residues/`, `mineral-fertilisers/`, `organic-fertilisers/`, `general/` and `projects/` (whose files mix the kinds: MONICA tells them by their content). The soil tables stay as they are. The directories keep their names; in the `format2` branch the fertilizer directories are spelled with a *z* (`mineral-fertilizers/`, `organic-fertilizers/`). MONICA 4 finds a file under either name, and `monica-run convert` writes the new name into the includes. Values keep their units (`[0.002, "d-1"]`); the descriptions of MONICA 3's `[value, "unit", "description"]` are left out. Work on a copy or a branch.

You don't have to convert your parameter files: MONICA 4 reads included files in both names. The branch [`format2`](https://github.com/zalf-rpm/monica-parameters/tree/format2) of monica-parameters is `master` converted this way; MONICA 4's release packages contain it. MONICA 3 reads only `master`.

______________________________________________________________________

## Differences you should know

Results

For the same inputs MONICA 4 gives MONICA 3's results - with these exceptions.

- **Left-out parameter sets are the general parameters.** A `site.json` without, say, `SoilMoistureParameters` got MONICA 3's built-in values, mostly zero; MONICA 4 uses the values of `monica-parameters/general/*.json`.
- **The soil layers are the site's.** MONICA 3 read `LayerThickness` and `NumberOfLayers` separately from `sim.json` and `site.json`; set only in `site.json`, the soil properties were cut into the site's layers but simulated with `sim.json`'s thickness. MONICA 4 uses one setting, in `site` (from `site.json` if both differ, with a warning).

Other differences:

|                                | MONICA 3                                                                                            | MONICA 4                                                                                        |
| ------------------------------ | --------------------------------------------------------------------------------------------------- | ----------------------------------------------------------------------------------------------- |
| Files                          | three files                                                                                         | one document; sections may be separate files                                                    |
| Shares                         | some in percent (`SoilOrganicCarbon`, `min-%-asw`, `trigger_if_nFC_below_%`, harvest `export`, ...) | all fractions (0-1); percent as `[80, "%"]`                                                     |
| Switches                       | `FrostKillOn`, `__enable_..._fix__`, `__disable_daily_root_biomass_to_soil__`, ...                  | `use_frost_kill`, `use_..._fix`, `use_daily_root_biomass_to_soil` (inverted), ...               |
| Units                          | mostly ignored                                                                                      | checked; converted where possible, an error where not                                           |
| Unknown keys                   | ignored                                                                                             | an error (in format 2); the converter keeps them as `x-...`                                     |
| Output names                   | MONICA 3's (`Yield`, `Mois`)                                                                        | readable names (`crop.yield`, `soil.moisture`); MONICA 3's with `{"include": "monica:monica3"}` |
| Unknown output names           | left out silently                                                                                   | left out with a message                                                                         |
| Comments                       | `"__key"` entries                                                                                   | `//` comments in `.jsonc` files; a `.json` file must be strict JSON                             |
| Includes                       | `["include-from-file", path]` anywhere, `["ref", ...]`                                              | `{"include": path}` for parameter sets and sections, ids into `library`                         |
| Climate columns                | `header-to-acd-names`: file column -> element                                                       | `columns`: element -> file column; units and calculations per column                            |
| Output file                    | `path-to-output` + `file-name`, relative to the working directory                                   | `file`, relative to the document                                                                |
| CSV output                     | no header, units or separator unless set                                                            | `,` with a header and a units row                                                               |
| Saving/loading the model state | supported                                                                                           | not yet                                                                                         |

______________________________________________________________________

## Where the keys of MONICA 3 went

| MONICA 3                                                                                                              | Format 2                                                                                                  |
| --------------------------------------------------------------------------------------------------------------------- | --------------------------------------------------------------------------------------------------------- |
| sim.json `crop.json`, `site.json`                                                                                     | - (one document)                                                                                          |
| sim.json `climate.csv`                                                                                                | `climate.files`                                                                                           |
| sim.json `climate.csv-options`                                                                                        | `climate.csv`                                                                                             |
| `climate.csv-options.start-date`, `end-date`                                                                          | `run.start`, `run.end`                                                                                    |
| `climate.csv-options.header-to-acd-names`                                                                             | `climate.csv.columns` (keyed the other way round)                                                         |
| `csv-separator`, `no-of-climate-file-header-lines`                                                                    | `separator`, `header_lines`                                                                               |
| `debug?`                                                                                                              | left out (`monica-run --log debug`)                                                                       |
| `include-file-base-path`                                                                                              | `include_base_path`                                                                                       |
| sim.json `UseSecondaryYields`, `NitrogenResponseOn`, `UseAutomaticIrrigation`, ...                                    | `parameters.simulation`: `use_secondary_yields`, `use_nitrogen_response`, `use_automatic_irrigation`, ... |
| sim.json `LayerThickness`, `NumberOfLayers`                                                                           | `site.layer_thickness`, `site.number_of_layers`                                                           |
| sim.json `Modules`                                                                                                    | `modules`                                                                                                 |
| sim.json `output`                                                                                                     | `output`                                                                                                  |
| `output.write-file?`, `path-to-output` + `file-name`, `csv-options`                                                   | `output.write_file`, `output.file`, `output.csv`                                                          |
| `output.events`: `"daily", [...]`                                                                                     | `output.events`: `{"event": "daily", "columns": [...]}`                                                   |
| site.json `SiteParameters`                                                                                            | `site`                                                                                                    |
| `SoilProfileParameters`                                                                                               | `site.soil_profile`                                                                                       |
| `Thickness`, `KA5TextureClass`, `Sand`, `Clay`, `Sceleton`                                                            | `thickness`, `ka5_texture_class`, `sand`, `clay`, `stone_content`                                         |
| `SoilOrganicCarbon` (%), `SoilRawDensity`, `SoilBulkDensity`                                                          | `organic_carbon` (fraction), `raw_density`, `bulk_density`                                                |
| `FieldCapacity`, `PermanentWiltingPoint`, `PoreVolume`, `pH`, `CN`                                                    | `field_capacity`, `permanent_wilting_point`, `pore_volume`, `ph`, `cn_ratio`                              |
| `SoilMoisturePercentFC` (%), `SoilAmmonium`, `SoilNitrate`                                                            | `initial_moisture_of_fc` (fraction), `nh4`, `no3`                                                         |
| `Latitude`, `Slope`, `HeightNN`, `NDeposition`                                                                        | `latitude`, `slope`, `elevation`, `n_deposition`                                                          |
| `pwpFcSatFunction`                                                                                                    | `pwp_fc_sat_function`                                                                                     |
| site.json `EnvironmentParameters`                                                                                     | `parameters.environment`                                                                                  |
| `AtmosphericCO2s`, `LeachingDepth`, `WindSpeedHeight`                                                                 | `atmospheric_co2_by_year`, `leaching_depth`, `wind_speed_height`                                          |
| site.json `SoilMoistureParameters`, `SoilOrganicParameters`, `SoilTemperatureParameters`, `SoilTransportParameters`   | `parameters.soil_moisture`, `soil_organic`, `soil_temperature`, `soil_transport`                          |
| crop.json `CropParameters`                                                                                            | `parameters.crop_module`                                                                                  |
| crop.json `crops`                                                                                                     | `library.crops`                                                                                           |
| `is-winter-crop`, `cropParams.species`, `cropParams.cultivar`, `residueParams`                                        | `is_winter_crop`, `species`, `cultivar`, `residue`                                                        |
| `perennialCropParams`                                                                                                 | `perennial_phase`                                                                                         |
| crop.json `cropRotation`                                                                                              | `rotation`                                                                                                |
| crop.json `cropRotations`                                                                                             | `rotations` (`cropRotation` inside: `rotation`)                                                           |
| `can-be-skipped`, `is-cover-crop`                                                                                     | `can_be_skipped`, `is_cover_crop`                                                                         |
| `MineralFertiliserApplication`, `OrganicFertiliserApplication`, `TillageApplication`, `IrrigationApplication`, `Seed` | `MineralFertilization`, `OrganicFertilization`, `Tillage`, `Irrigation`, `Sowing`                         |
| `partition` (mineral), `parameters` (organic)                                                                         | `fertilizer`                                                                                              |
| `Carbamid`, `NH4`, `NO3`                                                                                              | `urea`, `nh4`, `no3`                                                                                      |
| `PlantDensity`                                                                                                        | `plant_density`                                                                                           |
| `earliest-date`, `latest-date`, `min-temp`, `days-in-temp-window`                                                     | `earliest_date`, `latest_date`, `min_temperature`, `days_in_temperature_window`                           |
| `min-%-asw`, `max-%-asw` (%)                                                                                          | `min_asw`, `max_asw` (fractions)                                                                          |
| `max-3d-precip`, `max-curr-day-precip`                                                                                | `max_precip_3_days`, `max_precip_current_day`                                                             |
| `avg-soil-temp` (`depth`, `days`, `Tavg`)                                                                             | `avg_soil_temperature` (`depth`, `days`, `min_temperature`)                                               |
| Harvest `exported`, organ `export` (%)                                                                                | `export`, organ `export_share` (fraction)                                                                 |
| Cutting `cut-max-assimilation-rate` (%)                                                                               | `max_assimilation_rate_after_cut` (fraction)                                                              |
| `incorporation`, `incorporateIntoLayerNo`                                                                             | `incorporate`, `layer`                                                                                    |
| `N-demand`                                                                                                            | `n_demand`                                                                                                |
| `irrigateWhenCrop`, `startStage`, `endStage`                                                                          | `irrigate_when_crop`, `start_stage`, `end_stage`                                                          |
| `trigger_if_nFC_below_%`, `set_to_%nFC`, `calc_nFC_until_depth_m`                                                     | `trigger_below_nfc`, `fill_to_nfc` (fractions), `critical_moisture_depth`                                 |
| `startDate`, `endDate`/`stopDate`                                                                                     | `start_date`, `end_date`                                                                                  |
| `irrigationParameters`, `nitrateConcentration`                                                                        | `irrigation_parameters`, `nitrate_concentration`                                                          |
| SetValue `var`                                                                                                        | `output_id`                                                                                               |
| `runAtStartOfDay`                                                                                                     | `run_at_start_of_day`                                                                                     |

Every parameter with its old names is in the [format 2 reference](https://zalf-rpm.github.io/monica-documentation/latest/parameters/format2_reference/index.md).

______________________________________________________________________

## Programs that write MONICA 3 files

Scripts that generate `sim.json`/`crop.json`/`site.json` or server requests keep working. To move them to format 2:

1. Convert one generated set of files with `monica-run convert` (or a saved request with `monica-run resolve`) and compare it with what the script writes.
1. Write format 2 from the script. Old names are accepted with a warning in between, so the switch can be made step by step.
1. Run both and compare the results.

For Python, `zalfmas_common.model.monica_format2` (in [zalfmas_common](https://github.com/zalf-rpm/mas_python_common), `pip install zalfmas-common`) helps to build format 2 requests and to send parameter sets by hash to the servers.
