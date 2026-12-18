# MONICA: The Model for Nitrogen and Carbon Dynamics in Agro-Ecosystems

MONICA 4 - and the documentation of MONICA 3

This is the documentation of **MONICA 4**, the next major version of MONICA, with a new input format (*format 2*: one file per simulation, clear names, values with units), new ways to specify outputs, and exchangeable process modules. MONICA 4 is a re-implementation of MONICA in the [Odin](https://odin-lang.org) programming language; for the same input it gives the same results as MONICA 3, and it still reads MONICA 3's input files. See [What's new in MONICA 4](https://zalf-rpm.github.io/monica-documentation/latest/user_guide/whats_new/index.md).

**Using MONICA 3** (the C++ versions up to 3.7.x, with `sim.json`, `crop.json` and `site.json`)? Its documentation stays available: **[MONICA 3 documentation](https://zalf-rpm.github.io/monica-documentation/3.7/)** (also in the version selector at the top of each page).

For AI agents

[MONICA for AI agents](https://zalf-rpm.github.io/monica-documentation/latest/agents/index.md) is a compact guide to writing, checking and running MONICA 4 simulations, and [`llms.txt`](https://zalf-rpm.github.io/monica-documentation/llms.txt) indexes the Markdown versions of all pages.

## Introduction

This site is the official documentation of the MONICA model.

MONICA is a **dynamic, process-based simulation model** which describes transport and bio-chemical turn-over of carbon, nitrogen and water in agro-ecosystems. On **daily time steps** the most important processes in soil and plant are modeled mechanistically. They are linked in such way that feed-back relations of the single processes are reproduced as close to nature as possible. MONICA works **one-dimensional** and represents a space of 1 m2 surface area and, by default, 2 m depth (20 soil layers of 10 cm; both can be configured).

The acronym MONICA is derived from “**MO**del of **NI**trogen and **C**arbon dynamics in **A**gro-ecosystems”.

______________________________________________________________________

## What can MONICA do?

For daily time steps, MONICA calculates all processes that interact with the bio-chemical turn-over of carbon and nitrogen in soil and with their transport in soil, air and plant. A broad range of variables being of interest for the user can be accessed day-by-day. This could be easily measurable items, such as soil moisture, carbon and nitrogen contents, the crop’s biomass, or yield. These quantities are well suited to evaluate the performance of the MONICA simulations. However, MONICA also shows items that can only be quantified with great effort, such as nitrogen mineralization from crop residues or organic fertilizers, NH3-, N2O-, and CO2 emissions from soil, denitrification, potential groundwater recharge, crop evapotranspiration, or the leaching of nitrates into deeper soil layers.

*Figure 1: Scheme of MONICA*

______________________________________________________________________

## Which processes are described?

MONICA describes processes in the soil–plant system and the energy and matter exchange with the hydrosphere and atmosphere. Using daily weather data, it calculates the soil temperature for single discrete layers in the soil. The movement of water in the soil is modeled using a capacity approach. This approach assumes that water that cannot be stored in a soil layer will be passed on to the adjacent layer below. The layer’s storage capacity and its percolation rate are governed by its texture and soil organic matter content. Evaporation and water uptake by the root influence the water budget. If groundwater is accessible, capillary water can rise into the root zone.

Soil organic matter turnover is based on conceptual carbon pools, representing labile and stabilized carbon, each with two different turnover rates. Alongside, two populations of microbes, r- and K-strategists are represented, summing up to six organic carbon pools in total. Efficiency parameters determine CO2 losses from microbial turnover, and the C-to-N stoichiometry requires nitrogen to be released as ammonium (ammonification), accordingly. Through nitrification ammonium is turned into nitrate which may move with the water through the soil.

If oxygen is deficient, nitrate can be transformed into atmospheric nitrogen (denitrification), a process during which the greenhouse gas N2O is produced. The microorganisms facilitating these processes and producing CO2 from their metabolism are also simulated. When organic fertilizers are applied, gaseous NH3 is set free. Furthermore, also urea fertilizer hydrolyses in the soil and releases NH3.

The crop’s biomass increases according to the daily radiation and temperature. A target and a critical nitrogen concentration are calculated for the plant tissue. The first serves the calculation of nitrogen uptake from the soil, while the second is used to determine nitrogen deficiency. In the latter case, similar to drought stress, the crop’s daily growth increment will be reduced. In daily time steps the root grows into depth. The calculated root biomass is distributed to the discrete soil layers accordingly. The calculation of water and nitrogen uptake by the plant considers this distribution and consumes from the respective soil layers.

At harvest, crop residues remain. They are decomposed and contribute to soil organic matter pools, nitrogen mineralization, and CO2 release. Every organic material has its own properties which determine its decay. That way a lettuce leaf will be mineralized much faster than wheat straw. The parameter collection [monica-parameters](https://github.com/zalf-rpm/monica-parameters) currently contains parameters for about 25 crop species with more than 50 cultivars - cereals, maize, potato, sugar beet, rape, legumes, grassland and cover crops among them.

______________________________________________________________________

## MONICA’s crop growth concept

The crop growth concept of MONICA is based on the calculation of assimilate production from radiation using a simplified Farquhar approach that allows considering the effect of atmospheric CO2 concentrations on photosynthesis and transpiration. The efficiency of carbohydrate production is dependent on temperature. The virtual crop’s development from seed to harvest maturity is determined using the accumulating temperature. For each developmental stage, the distribution of carbohydrates within the crop is continuously adjusted. In early stages root and leaf growth is promoted, while shoot and fruit growth will be increasingly supported at later stages. The distributed carbohydrates will be converted into dry matter biomass and – in the case of leaves – also in leaf area. In turn, leaf area, as the main location for photosynthesis, finds its way into the calculation of carbohydrate production.

The amount of dry matter assigned to the root is distributed down the soil profile according to an empirical formula. The current rooting depth is depending on soil texture, but also on the crop itself. Further on, root length density limits the root’s ability to take up water and nitrogen.

From leaf area, the degree of soil coverage is estimated, which in turn determines the fraction of transpiration from total evapotranspiration. Actual evapotranspiration is calculated relative to a cut grass crop, using crop-specific coefficients. The resulting water loss is then – a sufficient supply assumed – taken from the respective soil layers according to the root distribution. In case water supply is insufficient and falls below a specific threshold value, crop growth will be reduced. This also applies in the case of nitrogen supply from soil being insufficient for maintaining the N concentration in the crop tissue above a critical level.

At harvest, marketable parts of the crop are removed, and the remaining residues are allocated to conceptual organic matter pools in the soil. Nitrogen in the crop is then divided between marketable yield and crop residues.

______________________________________________________________________

## Applications

MONICA has been applied so far in a range of research projects:

- The **LandCaRe 2020** project focused on the development of a knowledge platform on which stakeholders can access information on the expected impact of climate change on agriculture in Germany (BMBF Funding Focus *klimazwei*).
- In the **CarBioCial** project, three regions along a land use gradient in Southern Amazonia (Brazil) are currently analyzed to derive recommendations for a carbon-neutral land management under climate change conditions in Brazil (BMBF Funding Focus *Sustainable Land Management*).
- Within the **EVA2** project crop rotations for energy production are currently grown on different sites across Germany. MONICA is used to evaluate the impact of energy cropping on the environment, especially on groundwater recharge and nitrogen leaching (FNR).
- In **AgMIP**, MONICA contributed to multi-model ensembles for the assessment of uncertainty introduced into climate change impact assessments. Several model intercomparisons and improvements have been driven by this unfunded international initiative.
- Similarly, during the **MACSUR** project, MONICA simulates were fed into assessments of scaling effects, impact response surfaces and crop rotations. The community still collaborates on European climate change outlooks, especially involving legumes (EU FACCE JPI Knowledge Hub).
- Within the **SattGrün** project, MONICA was made fit for simulating grass communities of intensively managed hay meadows. First interfaces to remote sensing data were created, preparing a data assimilation pipeline (BMEL Funding Focus Innovation).
- We continued the data assimilation pipeline during the **Barley IT** project, simulating malting barley in France and Germany (EU Climate-KIC).
- The **KlimErtrag** and **ModOKlim** projects saw MONICA simulating climate change outlooks for crop production in Germany. Innovative remote sensing products were introduced for large-area assessments (BMEL).
- In **AdAgriF**, MONICA simulates crop yields and related greenhouse gas emission baselines for the Czech Republic as part of their upcoming national emission reporting (MŠMT ČR).
- In the framework of the **SpreeWasser:N** project, MONICA became part of ZALF’s irrigation advisory platform, allowing farmers to play field-specific irrigation scenarios for tactical planning (BMBF Funding Focus Water Extreme Events).
- In the **Safe-H2O-Farm** project, MONICA was prepared for simulating tomato production across the Mediterranean and its impact on nitrate leaching (EU Prima).
- During the **KIKompAg project**, we coupled MONICA with the GRASSMIND competition model to represent changes in grass communities responding to variations in water supply (BMBF Funding Focus Data Competences).

______________________________________________________________________

## Technical details

MONICA 3 was programmed in C++. MONICA 4 is a re-implementation in [Odin](https://odin-lang.org), a compiled systems programming language: the programs are single executables without further dependencies, run on Windows and Linux; simulations covering long periods of time run in seconds. With the same input, MONICA 4 gives the same results as MONICA 3; this is checked automatically for every change.

MONICA’s construction is modular. A central control module manages crop management actions (sowing, fertilization, irrigation, tillage, and harvest). These actions are sorted and assigned to the respective topical modules. The control module is also responsible for providing and outputting results. The topical modules calculate soil temperature, soil water dynamics, soil matter transport, soil organic matter turn-over, and crop growth. An additional central module saves relevant state variables for the respective soil layers.

In MONICA 4, the soil temperature and the evapotranspiration can also be computed by other models in the [Crop2ML](https://crop2ml.org) format (for example from the AMEI model intercomparison): instead of MONICA's own code, or alongside it for comparison. This is experimental and not yet ready for production use. See [Modules (Crop2ML)](https://zalf-rpm.github.io/monica-documentation/latest/user_guide/configuration/modules/index.md).

______________________________________________________________________

## History

### The development of MONICA

MONICA is a successor of the HERMES model. HERMES is a pure nitrogen model. It had to be modified to also support research questions on carbon dynamics under climate change. The simple algorithm for the calculation of nitrogen mineralization from soil organic matter was replaced by a more comprehensive one, which was taken from the Danish DAISY model (Abrahamsen and Hansen, 2000). It calculates the carbon turn-over and derives nitrogen dynamics from it. This approach also considers soil microbial biomass dynamics. Furthermore, the impact of atmospheric CO2 concentration on the crop’s photosynthesis and transpiration was introduced.

Using these algorithms, the increased photosynthesis and the improved water use efficiency of crops grown under elevated CO2 concentrations can be simulated according to observations made from free air carbon enrichment experiments. Finally, the new model, which was given the name MONICA, was equipped with automatically triggered fertilizing and irrigation routines. They enable MONICA to run in long-term scenarios without having to adjust the virtual crop’s management to gradually changing conditions.

### MONICA’s predecessor: the HERMES model

The HERMES model (Kersebaum 1989) was the first simulation model for the year-round simulation of N dynamics in agricultural sites developed in Germany. It uses a generic, photosynthesis-driven crop model, built on the archetype SUCROS (Van Keulen et al. 1982). This enables HERMES to consider a broad range of crops. In general, the process model comprises rather simple algorithms and requires easy-to-access input data only.

However, HERMES used some input information that was specific for Germany, such as the German soil classification system and Haude’s evapotranspiration factors. For this reason, it was not much used by international colleagues. In Germany, however, HERMES was applied in many case studies, including regional applications in combination with a geo-information system. More recent releases include alternative evapotranspiration algorithms and enable a less restrictive parameterization of the soil. This version was also applied outside Europe (Kersebaum et al. 2008). The HERMES model is considered the heart of MONICA.

### Including other models and algorithms

There were a few more functionalities that HERMES was lacking, and that were gradually added to MONICA. One of them was the soil temperature module, which was borrowed from the 4C forest simulation model (Bugmann et al., 1997). From the THESEUS modeling toolbox (Wegehenkel, 2000), the control of the water flux via an empirical conductivity parameter was added. This allowed the addition of a module for soil water freezing, thawing and for a snow layer. Groundwater dynamics were introduced, enabling the simulation of ascending water from surface-near groundwater (Khaledi et al., 2024b).

The crop module was enhanced by integrating a more sophisticated plant physiology module from ARCWHEAT1 (Mitchell et al., 1995). It allows to simulate the effect of elevated atmospheric CO2 concentrations on both the photosynthesis and the transpiration (Nendel et al., 2009). For this purpose, the Penman-Monteith equation for evapotranspiration (Allen et al., 1998) was introduced to MONICA, linking photosynthesis and transpiration via the stomata.

Root growth, as the part of MONICA linking the soil and plant part, has been taken from the EU-Rotate_N model (Rahn et al., 2010), but remaining with the 1D approach. The representation of rooting systems with different morphology originates from Pedersen et al. (2009) for annual or from Nendel and Kersebaum (2004) for perennial crops.

#### References

- Kersebaum, K.C. (1989): Die Simulation der Stickstoff-Dynamik von Ackerböden. Dissertation Universität Hannover.
- Van Keulen, H., Penning de Vries, F.W.T., Drees, E.M. (1982): A summary model for crop growth. In: Penning de Vries, F.W.T. & Van Laar, H.H. (Hrsg.): Simulation of plant growth and crop production. PUDOC, Wageningen, 87 - 97.
- Kersebaum, K.C., Wurbs, A., De Jong, R., Campbell, C.A., Yang, J., Zentner, R.P. (2008): Long term simulation of soil-crop interactions in semiarid southwestern Saskatchewan, Canada. European Journal of Agronomy 29, 1-12

______________________________________________________________________

## Publication & How to Cite MONICA

### Official References

**Nendel, C., M. Berg, K.C. Kersebaum, W. Mirschel, X. Specka, M. Wegehenkel, K.O. Wenkel and R. Wieland (2011)**: *The MONICA model: Testing predictability for crop growth, soil moisture and nitrogen dynamics.* Ecological Modelling, 222(9), 1614–1625. <https://doi.org/10.1016/j.ecolmodel.2011.02.018>

**Nendel, C., M. Berg, R. Escueta, G. Ghazaryan, L. Inforsato, B. Kamali, M. Palka, A. Raza, E. Rezaei, X. Specka and J. Yu (2025)**: *The MONICA agroecosystem model.* In: *Current crop models: State-of-the-art and future developments*, pp. 555–596. <https://doi.org/10.19103/AS.2025.0155.19>

### How to Cite MONICA

When using MONICA in publications, please cite the main model description paper (Nendel et al., 2011). For studies using recent developments or the current MONICA framework, we additionally recommend citing the book chapter by Nendel et al. (2025).

#### In-text citation example

> “Simulations were performed using the MONICA agro-ecosystem model (Nendel et al., 2011; Nendel et al., 2025).”

#### Full reference example

> Nendel, C., M. Berg, K.C. Kersebaum, W. Mirschel, X. Specka, M. Wegehenkel, K.O. Wenkel and R. Wieland (2011): *The MONICA model: Testing predictability for crop growth, soil moisture and nitrogen dynamics.* Ecological Modelling, 222(9), 1614–1625. https://doi.org/10.1016/j.ecolmodel.2011.02.018
>
> Nendel, C., M. Berg, R. Escueta, G. Ghazaryan, L. Inforsato, B. Kamali, M. Palka, A. Raza, E. Rezaei, X. Specka and J. Yu (2025): *The MONICA agroecosystem model.* In: *Current crop models: State-of-the-art and future developments*, pp. 555–596. https://doi.org/10.19103/AS.2025.0155.19

### BibTeX entries

```
@article{NENDEL20111614,
    title = {The MONICA model: Testing predictability for crop growth, soil moisture and nitrogen dynamics},
    journal = {Ecological Modelling},
    volume = {222},
    number = {9},
    pages = {1614-1625},
    year = {2011},
    issn = {0304-3800},
    doi = {https://doi.org/10.1016/j.ecolmodel.2011.02.018},
    url = {https://www.sciencedirect.com/science/article/pii/S0304380011000998},
    author = {C. Nendel and M. Berg and K.C. Kersebaum and W. Mirschel and X. Specka and M. Wegehenkel and K.O. Wenkel and R. Wieland},
    keywords = {Simulation model, Climate change, Validation, Crop rotation, Yield prediction},
    abstract = {A fundamentally revised version of the HERMES agro-ecosystem model, released under the name of MONICA, was calibrated and tested to predict crop growth, soil moisture and nitrogen dynamics for various experimental crop rotations across Germany, including major cereals, sugar beet and maize. The calibration procedure also included crops grown experimentally under elevated atmospheric CO2 concentration. The calibrated MONICA simulations yielded a median normalised mean absolute error (nMAE) of 0.20 across all observed target variables (n=42) and a median Willmott's Index of Agreement (d) of 0.91 (median modelling efficiency (ME): 0.75). Although the crop biomass, habitus and soil moisture variables were all within an acceptable range, the model often underperformed for variables related to nitrogen. Uncalibrated MONICA simulations yielded a median nMAE of 0.27 across all observed target variables (n=85) and a median d of 0.76 (median ME: 0.30), also showing predominantly acceptable results for the crop biomass, habitus and soil moisture variables. Based on the convincing performance of the model under uncalibrated conditions, MONICA can be regarded as a suitable simulation model for use in regional applications. Furthermore, its ability to reproduce the observed crop growth results in free-air carbon enrichment experiments makes it suited to predict agro-ecosystem behaviour under expected future climate conditions.}
}
```

Book chapter:

```
@inbook{inbook,
    author = {Nendel, Claas and Berg, Michael and Escueta, Rachel and Ghazaryan, Gohar and Inforsato, Leonardo and Kamali, Bahareh and Palka, Marlene and Raza, Ahsan and Rezaei, Ehsan and Specka, Xenia and Yu, Jing},
    year = {2025},
    month = {12},
    pages = {555-596},
    title = {The MONICA agroecosystem model},
    isbn = {9781801469722},
    doi = {10.19103/AS.2025.0155.19}
}
```

### Model Version & Software Archive

A DOI for the MONICA source code is not yet available. Until further notice, please cite the model using the official MONICA reference listed above and include the version used in your study.

______________________________________________________________________

## Quick start

### 1. Download and extract

Get the latest package for your system from the [GitHub releases page](https://github.com/zalf-rpm/monica/releases):

- **Windows** (x64, Windows 10 or newer): `monica_win64_<version>.zip`
- **Linux** (x86-64, any distribution with glibc 2.28 or newer): `monica_linux-x64_<version>.zip`

Extract it to a simple location, e.g. `C:\monica\` or `~/monica/`. Nothing needs to be installed. The folder looks like this:

```
monica
├── bin                  monica-run and the MONICA servers
├── documentation        the format 2 reference and its JSON Schema
├── monica-parameters    crop, fertilizer and general parameters
└── projects             examples, each with a README
```

### 2. Run the example simulation

```
cd C:\monica\projects\Hohenfinow2-single-run
..\..\bin\monica-run.exe hohenfinow2.jsonc
```

```
cd ~/monica/projects/Hohenfinow2-single-run
../../bin/monica-run hohenfinow2.jsonc
```

This runs seven years of a crop rotation at Hohenfinow (Germany) and writes `sim-out.csv`.

### 3. Verify and use

- If `sim-out.csv` appears, MONICA is working.
- The whole simulation - climate, site and soil, crops, management and outputs - is in the one file `hohenfinow2.jsonc`. Copy the project folder and edit that file for your own simulations; the [configuration overview](https://zalf-rpm.github.io/monica-documentation/latest/user_guide/configuration/overview/index.md) explains it.
- `projects/Hohenfinow2-format2-features` shows more of the format: shared files, several rotations, a climate scenario, and converting MONICA 3 input files.
