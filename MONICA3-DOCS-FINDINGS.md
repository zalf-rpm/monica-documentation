# MONICA 3 documentation (master): errors and inconsistencies

Checked against the C++ MONICA, branch `master` of /home/berg/GitHub/monica
(`src/core/*.cpp`; MONICA 4 gives the same results, so its code was used to
confirm where helpful). Line numbers are those of `git show master:<file>`.
Severity: **E** = wrong (formula/unit/statement contradicts the code),
**I** = inconsistent or misleading, **T** = typo/formatting.

The same corrections are already made in the MONICA 4 copies (branch
`monica-4`, `docs/model_science/**`); for the 3.7 docs they would be the same
edits.

## Soil temperature (`docs/model_science/soil_processes/soil_temperature.md`)

1. **E** l.5 heat conductivity: the formula lacks the factor 0.001 of
   Neusypina's cal cm-1 s-1 K-1 form. Code (`soiltemperature.cpp:135-142`):
   `λ = (3.0·ρB − 1.7)·0.001 / (1 + (11.5 − 5.0·ρB)·e^(−50·(θ/ρB)^1.5)) · 418.4`
   [J m-1 s-1 K-1] (the code then multiplies by 86400 for J m-1 d-1 K-1).
   Fix: add `\cdot 0.001` to the numerator.
2. **E** l.5/9 θ is not the current soil moisture: the code uses a *constant*
   moisture, `pt_SoilMoisture` (= `SoilMoisture` in
   `general/soil-temperature.json`, 0.25 m3 m-3) (`soiltemperature.cpp:69,134`).
   Fix: "θ: soil moisture, a constant parameter (`SoilMoisture`, 0.25 m3 m-3)".
3. **T** l.8 unit of ρB `Mg m^-1` → `Mg m^-3` (g cm-3); "raw density" → "bulk density".
4. **E** l.30/36 α(t) is not the albedo. Code (`soiltemperature.cpp:352-359`):
   `α = 0.1 + c·d + (1 − c)·(1 − d)` with the crop's soil coverage c and a
   damping factor d = 0.8 (fixed). Also: a negative surface temperature is
   halved, and under snow the surface temperature is the temperature under
   the snow (`:362-367`). Fix: rename α to "shading/damping coefficient" with
   this formula, add the two rules.
5. **T** l.30 `T_s(t_\Delta t)` → `T_s(t-\Delta t)`.
6. **I** l.39 "limited to values above 8.33 MJ m-2 d-1": the code sets
   Rg = max(8.33, Rg) (`:350`). Fix: "Rg below 8.33 MJ m-2 d-1 is set to 8.33".
7. **T** l.19 "quarz" → "quartz".
8. **I** The page cites the 4C model as Lasch et al. (2002), index.md
   ("Including other models") as Bugmann et al. (1997). Use one.

## Evaporation (`docs/model_science/soil_processes/evaporation.md`)

9. **E** l.5 ET0: `900/(γ + 273)` → `900/(T + 273)`;
   denominator `γ·(1 + r_a/r_s)` → `γ·(1 + r_s/r_a)` (code
   `soilmoisture.cpp:1320-1324`, the same in `crop-module.cpp`). `G` is not
   computed (G = 0, daily step) - say so.
10. **E** l.44-46 Figure 1 caption names the water-availability factor
    `ε_2(z)`; it is `ε_1(z)` (text l.35).
11. **E** l.50 deprivation factor. Code (`soilmoisture.cpp:1440-1462`):
    `ε2 = (a1 − a2) / (ln(ζ+1) − ζ/(ζ+1))`, with `a1 = ln((Z/Δz + ζ·z)/(Z/Δz + ζ·(z−1)))`,
    `a2 = ζ/((Z/Δz)·(ζ+1))` (and for |ζ| < 0.0003:
    `ε2 = 2/(Z/Δz) − (2z − 1)/(Z/Δz)^2`). The page has
    `(a1 − a2)·(ζ+1)/(log(ζ+1) − ζ)`. Also l.57 `ζ·Z` → `ζ·z`.
12. **I** l.60/62/69 units: `Z_Emax` (`MaximumEvaporationImpactDepth`) is in
    **dm**, Δz in dm too (code: `deprivationDepth / (layerThickness·10)`), not m.
    In MONICA 3 the layers affected are the layer *indices* below
    `MaximumEvaporationImpactDepth` (`soilmoisture.cpp:1083`), i.e. exactly the
    depth only with 10 cm layers.
13. **I** l.74 ε3: the code gives 0.1 when θz < θz−1 (strictly), 1.0 otherwise
    (`:1096-1105`); the page says `≤`.
14. **I** missing: the potential ET is capped at `MaxPotentialEvapotranspiration`
    (6.5 mm d-1, HERMES; `:1031-1032`); a pond evaporates with Kc 1.1
    (`:1040`) - "10 % higher" is only right when the crop's Kc is 1.0; the
    FAO-56 dual Kc method (`dualKcMethod`, `:1062-1070`) is not described.

## Soil moisture (`docs/model_science/soil_processes/soil_moisture.md`)

15. **E** l.27/37-38 ET0 (same as 9): `r_s/r_a` in the denominator, and the
    labels are swapped (`r_s` "Atmospheric resistance", `r_a` "Surface
    resistance"): r_a = 208/u2 is the aerodynamic, r_s = 100/1.44 the surface
    resistance.
16. **E** l.42-44 `γ = 6.65·10^-4·P` with P in **kPa**, not Pa
    (`soilmoisture.cpp:1263-1266`, P = 101.3·((293 − 0.0065·z)/293)^5.26).
17. **E** l.68 Wessolek2009 table: `airCapacity` is the air capacity
    (saturation − field capacity) and `nFieldCapacity` the usable field
    capacity (field capacity − wilting point), both in vol-%. MONICA computes
    saturation = fieldCapacity + airCapacity, PWP = fieldCapacity −
    nFieldCapacity (`mas_cpp_misc/soil/soil.cpp`, Odin
    `monica/soil/soil_tables.odin:160-167`). The page says
    "`airCapacity` = PS and `nFieldCapacity` = WP".
18. **I** l.173-174 "As a temporary workaround, a fixed value of lambda = 1.0
    is noted in conversion.cpp": that line is commented out
    (`mas_cpp_misc/soil/conversion.cpp:80`); MONICA always uses the texture
    formula. Fix: say it is an inactive note.
19. **I** l.142 "soil_io3.py" is not part of MONICA (it is in the Python
    tooling); give the C++ location only or name the repository.
20. **I** l.23 groundwater "oscillates between given maximum and minimum
    levels with a period of one year": the month of the minimum is a
    parameter (`MinGroundwaterDepthMonth`) - mention it.

## Soil frost (`docs/model_science/soil_processes/soil_frost.md`)

21. **E** l.7 `θ_FCmf = θ + (1 + θ·(13.05·θ^1.06))`; code
    (`frost-component.cpp:142`): `θ + (1 + 13.05·θ^1.06)·θ` (then ×100, vol-%).
22. **E** l.25 frost depth: the code is
    `zF = sqrt((qQ/2)^2 + 2·λ_frozen·dd_n/QI) − qQ/2` (`:263-264`): the
    conductivity of the frozen soil λ_frozen (computed from θ_FCmf), not θ_FCmf
    itself, and `− qQ/2` outside the root. Also `\ cdot` is broken LaTeX.
23. **T** l.5 "Hanson et al. (2004)" → "Hansson" (as in the references).
24. (withdrawn: λh of the unfrozen soil is in W m-1 K-1 = J m-1 s-1 K-1, as
    the page says; the frozen soil's is in MJ m-1 d-1 K-1.)

## Snow (`docs/model_science/soil_processes/snow.md`)

25. **E** l.14/22 `N_l = n_l·k_l`, `N_s = (1−n_l)·k_s`: the precipitation is
    missing: `N_l = n_l·k_l·N`, `N_s = (1−n_l)·k_s·N` (`snow-component.cpp`
    `calcNetPrecipitation`); k_l, k_s are factors (no unit), not mm.
26. **I** l.30-34 fresh snow density: ρmax is the *additional* density
    (`SnowMaxAdditionalDensity`), and the temperature factor is limited to
    0..1 (`:263-282`).
27. **E** l.57 refreeze: `W_sf = P1·(T_rf − min(T_a, 0))^P2` with the refreeze
    temperature T_rf (−1.7 °C, `RefreezeTemperature`), not the melt
    temperature T_sm (`:236-247`); at most the liquid water in the snow.
28. **E** l.81 `W_s = W_f · W_l` → `W_s = W_f + W_l` (`:137`).
29. **I** l.65-69 retention capacity is a fraction (kg kg-1), bounded by
    `SnowRetentionCapacityMin/Max` (`:313-328`), not mm.
30. **T** l.103 duplicated "$W_l$ > $W_{sr}$"; also no release on a day with
    refreezing (`:143-145`).
31. **T** l.117-118 the symbols are swapped: ρW is the density of water,
    ρs of snow; S is in mm.

## Nitrification and denitrification (`.../nitrification_and_denitrification.md`)

32. **T** l.11 `f_N(θ)` is Figure 1, not Fig. 3.
33. **I** l.24-25/37-38 units: `K_DO` (`SpecAnaerobDenitrification`) is a
    coefficient (kg N per kg CO2-C), `V_NO3` (`TransportRateCoeff`) a rate
    coefficient [d-1], `C_NO3` the NO3 content [kg N m-3]
    (`soilorganic.cpp:1343-1373`).
34. **I** missing: the STICS nitrification/denitrification/N2O alternative
    (`sticsParams`, `use_n2o`/`use_nit`/`use_denit`, since 3.2.0).

## Matter transport (`.../matter_transport.md`)

35. **T** l.9 unit of D `m2 m-1` → `m2 d-1`.
36. **I** l.30 dispersion length 0.05 → 0.049 m (`DispersionLength`,
    `general/soil-transport.json`).
37. **T** l.75-77 "und" → "and", `d––1` → `d-1`.

## Root growth (`docs/model_science/crop_processes/root_growth.md`)

38. **E** l.5-19 the soil-specific maximum rooting depth formula is the old,
    now commented-out one. Code (`crop-module.cpp:215-245`, only with
    `AdjustRootDepthForSoilProps`, default true):
    `R_max = R_crop·(1 + R_S)·(1 + R_D)`, `R_S = −0.6·(f_S − 0.5)`,
    `R_D = −0.3·(ρB/1000 − 1)` (top layer's sand and bulk density), then
    limited to `ImpenetrableLayerDepth`. Also l.8/15 R_Bmax is labelled first
    crop-specific, then soil-specific.
39. **T** l.39/41 broken math delimiters (`$$ ... $` and `$$R_z$`).
40. **I** l.17 ρB in the old formula is in g cm-3, not kg m-3.

## Transpiration (`docs/model_science/crop_processes/transpiration.md`)

41. **E** l.5 ET0: same as 9 (`900/(T+273)`, `r_s/r_a`).
42. **E** l.30 the crop's surface resistance is `r_s = r_1/1.44`
    (`crop-module.cpp:3774`); `r_1/(LAI·h_c)` is commented out.
43. **E** l.58 stomata resistance (Yu et al. 2001):
    `r_1 = C_a·(1 + VPD/β) / (α·A_g)` with the saturation deficit VPD and the
    parameters `SaturationBeta`, `StomataConductanceAlpha`
    (`crop-module.cpp:3763-3770`), not `1 + e_a/e_s`.
44. **E** l.66-73 (and photosynthesis.md l.154-159) CO2: the
    `222 + e^(0.0119·(t−1580))` curve is not in MONICA 3. Without a CO2
    value (climate `co2` column or `AtmosphericCO2`), MONICA uses logistic
    RCP curves (`monica-model.cpp:909-940`; RCP 8.5 unless `rcp` is set) plus
    `2.5·sin((t−0.5)/0.1592)`.
45. **E** l.112 the deficit formula is garbled (`d·1000`); the code: deficit =
    max(0, planned uptake − (θ − θPWP)·Δz·1000) per layer. And it is missing
    that what a layer can't give is passed on to the deeper root layers
    (`crop-module.cpp`, water uptake loop) - the main mechanism.
46. **T** l.83 "ncrop-specific" → "crop-specific"; l.126 "(Fig.)" → "(Fig. 1)".

## Photosynthesis (`docs/model_science/crop_processes/photosynthesis.md`)

47. **E** l.14 overcast fraction: `(R_c − 0.5·R_s·10^6)/(0.8·R_c)` (MJ → J),
    bounded 0..1 (`crop-module.cpp:2262-2266`); the page has 10^9. l.17 unit
    `MJ m^2` → `MJ m-2`.
48. **E** l.32/36 `1 − e^(PHC4/PHC3)` → `1 − e^(−PHC4/PHC3)` (both cases,
    and for PHOL) (`:2280, 2293`).
49. **E** l.59/73 X and Y: `X = ln(1 + 0.45·R_c/(N_eff·3600)·ε_N/(h_p·A))`
    (`:2228`); the page puts the bracket around `(1+0.45·R_c)/(N_eff·3600)`.
50. **E** l.80 `PHOH1 = 5·A·N_eff·Z/(1+Z)` (`:2287`), not `5·A·ε_N·...`.
51. **E** l.92 `h_p = sin((90 + δ − φ)·π/180)` (`:2224`), not
    `sin(90 + δ + φ)·(π/180)`; it is dimensionless.
52. **E** l.116 `R_c = 0.5·1300·R̄·e^(−0.14/(R̄/(N_astro·3600)))` (`:1163-1166`).
53. **I** l.42/50 the light interception `1 − e^(−k·LAI)` has a configurable
    extinction coefficient (`LightExtinctionCoefficient`, since 3.6.54), not
    fixed 0.8; l.50 `e{-0.8...}` broken LaTeX.
54. **I** l.44/46 PHC4 uses the *astronomic* day length ("Atmospheric").
55. **I** missing: the optional hourly FvCB photosynthesis
    (`__enable_hourly_FvCB_photosynthesis__`) and the Wang-Engel temperature
    responses.

## Phenology (`docs/model_science/crop_processes/phenology.md`)

56. **E** l.13 emergence needs the top layer's moisture above PWP + **20 %**
    of the available water and at most field capacity, and only with
    `EmergenceMoistureControlOn` (`crop-module.cpp:1409-1415`); the page says
    30 %. The sentence ends mid-way ("the topsoil layer").
57. **I** l.99-101 vs. the stage tables: the event table counts MONICA's
    internal stages from 0, the tables from 1. For maize (7 stages) the
    anthesis event is the internal 4→5 transition = the end of table stage 5,
    but the maize table marks **anthesis** on stage 4; it also has no
    **maturity** row (internal 5→6 = end of table stage 6). Fix: say "the
    event fires at the end of the marked stage" and move/add the maize marks.
58. **I** l.54/70 `d_VT`, `d_VR` are days, not °C d.
59. **I** l.88 refers to `sim.json` for `EmergenceMoistureControlOn` - fine
    for 3.x; mention the defaults.

## Other crop pages

60. **I** `n_concentration.md` l.5/8: W is above- **and** below-ground
    biomass in t ha-1, and a (`NConcentrationPN`) is in % (the code divides by
    100) (`crop-module.cpp:3015-3019`).
61. **E** `oxygen_deficiency.md` l.3-8: the time to the full effect is not 4
    days but the stage-specific crop module parameter `TimeUnderAnoxiaThreshold`
    (since 3.6.27); its default is **365 days since 3.7.3** (commit e1462d56),
    which practically switches oxygen stress off - worth a warning on the page.
    The air content is the mean over max(30 cm, rooting depth)
    (`crop-module.cpp:1308-1338`).
62. **T** `respiration.md` l.3/42 "und" → "and", "Hrsg." → "Eds."; l.9-12
    the unit "[Pa]" for the maintenance respiration is surely wrong (it is an
    amount of assimilates per day; not checked further).
63. **I** `drought_stress.md` l.15 is right, but incomplete: the gross
    assimilates (as CH2O) are also multiplied by `FieldConditionModifier`, the
    frost and the oxygen factor (`crop-module.cpp:2708-2722`) - so
    `oxygen_deficiency.md` l.19 "Oxygen stress reduces root water uptake"
    should add "and the assimilation".
64. **T** `leaf_area_and_ground_coverage.md` l.5 `DD_{ads}` vs l.13 `DD_{acts}`.
65. **T** `n_uptake.md` l.23 "Wurzel" → "root"; l.41/47 `N_mas` undefined
    (= N_konv max); l.81 D0 = 2.14·10^-4 m2 d-1 (`DiffusionCoefficientStandard`
    0.000214), not 2.14·10^-5; l.17 the 6 kg cap is `MaxCropNDemand` (a
    parameter).

## Other pages

66. **E** `index.md` l.20 "MONICA is able to simulate eight different
    crops" - monica-parameters has 54 crop files (species and cultivars of
    about 50 crops). Fix: "dozens of crops; see the parameter repository".
67. **I** `index.md` l.11 "2 m depth": the depth is the number of layers ×
    thickness (default 20 × 0.1 m = 2 m), configurable.
68. **T** `model_testing_and_applications.md` l.1-7: no H1 (starts with `##`),
    and the `---` right after the paragraph turns l.3-6 into a setext heading
    (needs a blank line before `---`).
69. **I** `model_testing_and_applications.md` l.97-101: Figure 4 (ET.png) has
    Figure 3's caption.
70. **T** `faq_and_support.md` l.96 "examples.." → "examples.".
71. **T** `user_guide/configuration_files/config_overview.md` l.180
    `include-file-base-pth` → `include-file-base-path`.
72. **T** `user_guide/configuration_files/config_site_json.md` l.285
    `MinGroundwaterDept` → `MinGroundwaterDepth`.

73. **E** `soil_temperature.md` l.16-23: the specific heat capacities are in
    J kg-1 K-1 and the densities in kg m-3 (parameters `SpecificHeatCapacity*`,
    `Density*`); the page gives J m-3 K-1 and Mg m-3 for them.
74. **T** `soil_temperature.md` l.43-45: the reference list is cut off after
    the first, incomplete entry (Lasch 2002, Neusypina 1979, Williams 1984
    missing).
75. **I** `user_guide/versions.md`: the published releases 3.7.0
    (2026-10-29), 3.7.1 (2026-10-29) and 3.7.4 (2026-11-11, "Latest") are
    missing; "Compatibility guidance" doesn't mention that 3.7.0, 3.7.1 and
    3.7.4 each change results. The 3.7 documentation should list them.
76. **I** `model_testing_and_applications.md` l.97-101 (see 69): the right
    caption for ET.png (ETa/ETp for the sowing dates 5 Oct, 20 Oct, 5 Nov,
    panels a and b) needs its source study - the MONICA 4 copy has a neutral
    caption.
77. **I** `root_growth.md`: the switch `__enable_PASW_root_penetration__`
    (since 3.6.54; on by default only in 3.7.2, off again since 3.7.3) isn't
    mentioned.

Not checked in depth: `references/publications.md` (bibliography), the
parameter reference pages (another part of the MONICA 4 work), the
installation/run pages. The config pages were checked by key: every key they
name is read by the C++ code except the two typos above (71, 72).

## Parameter reference pages (from writing the MONICA 4 parameter pages)

- `parameters/soil_parameters/soil_organic_parameters.md`: names
  `__enable_kaiteew_MoistureOnDecompostion__`; the real key is
  `__enable_kaiteew_MoistOnDecompostion__`. Its example (q10 2.95, ...) doesn't
  match `general/soil-organic.json` (3.15, ...).
- `parameters/soil_parameters/soil_moisture_parameters.md`: "liquid and soil
  fractions" -> "solid".
- Typos: cultivar page "steam or shoot"; crop residue page "intepreted"; crop
  overview "fo", "can be reference".
- Mineral fertiliser table rounds ALZON's urea/nitrate shares (0.46/0.21 vs
  0.45833/0.20833 in the file).
- Crop residue page: the claim that Cap'n Proto loses `CorgContent` is unchecked.
- `user_guide/configuration_files/config_site_json.md`: typo `MinGroundwaterDept`;
  the defaults `MaxGroundwaterDepth` 18 / `MinGroundwaterDepth` 20 look swapped
  (so does `general/environment.json` in monica-parameters).

## Installation, run and server pages

- windows_compilation: step 5 has two commands on one line (`cd C:\zalf-rpm\monica .\_cmake_win64\...`);
  `-o` without a file name; the vcpkg tag hardcoded (`2025.10.17`) instead of `vcpkg_tag.txt`.
- dependencies_and_python: typos "environmment", "MONICNA", "Insall", "infrastucture".
- command_line: lists `monica-capnp-proxy` (does the C++ have it?); section 7's
  `sim.json` uses `"crop"`/`"site"`/`"climate"` instead of `"crop.json"`/`"site.json"`/`"climate.csv"`;
  `%USERPROFILE\MONICA` lacks a `%`; section 6 describes the installer and PATH
  although Windows has had a ZIP since 3.6.12; typo "The converted combines".
- docker: `-p 6666:7777` in the example; `monica_instance` (missing "s") 4 times;
  "-rm" for `--rm`; "internal proxy hosts" meaning ports; typo "restart if".
- python_producer_consumer: `echo %MONICA_PARAMETERS` lacks a `%`; the
  `run_producer(server={...})` / `run_consumer(... path_to_output_dir=...)`
  signatures look wrong, one call has an extra `)`; typo "succesfully".
- monica_server: the "connect" example uses wildcard addresses (`-ci -i tcp://*:5555`)
  against the same section's rule; the Docker port table lacks 7788; typo "A process the provides".
- hpc: "--output-adress"; the `-p` default described as "Use an explicit proxy
  backed address" (really `tcp://localhost:6666`); section 11 `--b 6677`, `monica zmq-server`.
- singularity: example tag 2.2.1.170 is very old; squeue format `%.20 B`; typo "fewer CPUs that".
- rundeck: all six screenshots have the alt text "Rundeck Login Page"; about 20 trailing blank lines.
- troubleshooting: "cd _cmake release"; "mkdor -p"; mismatched quotes in
  "Climate file not found”; the port-binding fix says "different host ports" but shows the same.
