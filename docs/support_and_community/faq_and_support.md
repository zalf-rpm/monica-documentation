# FAQ & Support

This page answers common questions about MONICA and points you to resources for installing and running the model, getting help, reporting issues, and contributing to the project.

---

## Frequently Asked Questions

### General

**What is MONICA?**

MONICA (Model for Nitrogen and Carbon dynamics in Agro-ecosystems) is a dynamic, process-based crop and soil model developed at the Leibniz Centre for Agricultural Landscape Research (ZALF). It simulates crop growth, soil water, nitrogen and carbon dynamics on a daily time step.

For a general introduction to the model and its scientific foundations, see the [MONICA Overview](../index.md).

**Is MONICA free to use?**

Yes. MONICA is open-source software distributed under the **Mozilla Public License v2.0 (MPL-2.0)**. 

The project resources are publicly available on GitHub:

- [MONICA source code](https://github.com/zalf-rpm/monica)
- [MONICA parameter sets](https://github.com/zalf-rpm/monica-parameters)
- [MONICA documentation](https://github.com/zalf-rpm/monica-documentation)

Review the license terms before redistributing MONICA or publishing modified source files.

**Which crops can MONICA simulate?**

The MONICA parameter repository contains parameter sets for numerous annual and perennial crops, including winter and spring wheat, maize, barley, rye, rapeseed, potato, sugar beet, soybean, tomato, and several grass and grass-legume mixtures. 

See the [crops directory in the monica-parameters repository](https://github.com/zalf-rpm/monica-parameters/tree/master/crops) for the available species and cultivar parameter files.

The presence of a parameter set does not guarantee that it has been calibrated or validated for every location, climate, soil, or application. Users should evaluate model performance against suitable observations before applying a parameter set in a new context.

**Which operating systems does MONICA support?**

MONICA runs on **Windows** (x64) and **Linux** (x86-64).

MONICA 4 comes as ready-to-run packages for both: unpack the ZIP from the [MONICA Releases page](https://github.com/zalf-rpm/monica/releases) and run - on Linux on any distribution with glibc 2.28 or newer. macOS is not officially supported; MONICA can be [built from source](../user_guide/installation/building.md) there at your own risk.

**What is the difference between MONICA 4 and MONICA 3?**

MONICA 4 is MONICA re-implemented in the Odin programming language. For the same input it gives the same results as MONICA 3.7, and it still reads MONICA 3's input files. New are the input format (format 2), more output possibilities, exchangeable process modules and the release packages for Linux. See [What's new in MONICA 4](../user_guide/whats_new.md). The documentation of MONICA 3 stays available: [MONICA 3 documentation](https://zalf-rpm.github.io/monica-documentation/3.7/).

**Can I keep using my MONICA 3 files?**

Yes. `monica-run sim.json` runs them as before. `monica-run --convert sim.jsonc sim.json` converts them into one format 2 file that gives the same results; see [Converting from MONICA 3](../user_guide/configuration/converting_from_monica_3.md).

**Where can I find the MONICA parameter files?**

The official parameter sets are maintained in the [monica-parameters repository](https://github.com/zalf-rpm/monica-parameters).

The repository contains:

- crop species and cultivar parameters
- crop residue parameters
- soil parameters
- mineral fertilizer parameters
- organic fertilizer parameters
- general model parameters
- example project configurations

MONICA 4's release packages contain them in the format 2 names (branch `format2` of the repository). MONICA 4 reads both the old and the new names. It doesn't need the `general` and `soil` files: their values are built in, so a simulation only reads the crops and fertilizers it uses.

---

### Installation & Build

**How do I install MONICA?**

Download the package for your system from the [MONICA Releases page](https://github.com/zalf-rpm/monica/releases) and unpack it; no installation program is needed. See [Release packages](../user_guide/installation/release_packages.md).

For MONICA 3 on Windows: starting with MONICA 3.6.12, the Windows version is distributed as a ZIP archive rather than through a traditional installer.

Download the latest `monica_win64_<version>.zip` package from the [MONICA Releases page](https://github.com/zalf-rpm/monica/releases), then extract it to a convenient location, for example: `C:\monica\`. No installation program is required. A Windows quick start guide is also available on the [Overview](../index.md) page.

For detailed instructions, see:

- [Release packages (Windows, Linux)](../user_guide/installation/release_packages.md)
- [Building from source](../user_guide/installation/building.md)
- [Python support and dependencies](../user_guide/installation/dependencies_and_python.md)
- [Troubleshooting installation and setup](../user_guide/troubleshooting/troubleshooting_installation.md)

**How do I compile MONICA from source?**

See [Building from source](../user_guide/installation/building.md): MONICA 4 builds on Linux and Windows with [pixi](https://pixi.sh), which fetches the compiler and all tools itself.

---

### Running MONICA

**How do I run MONICA as a standalone command-line application?**

Use the `monica-run` executable with a simulation file: `monica-run path/to/simulation.jsonc` (format 2) or `monica-run path/to/sim.json` (MONICA 3 files).

See [Running MONICA from the Command Line](../user_guide/how_to_run/command_line.md) for command-line options and examples.

**Can MONICA be run with Python?**

Yes. Python scripts can prepare simulation jobs and communicate with MONICA workers using the documented producer-consumer pipeline.

For standalone workflows, Python can also invoke the `monica-run` executable as an external process.

See [Running MONICA with the Python producer-consumer pipeline](../user_guide/how_to_run/python_producer_consumer.md) for requirements and examples.

**Can MONICA run in Docker?**

Yes. A Docker image runs MONICA workers and the associated proxy services. See [Running MONICA in Docker](../user_guide/how_to_run/docker.md) for the image, ports, environment variables, and example commands.

**How do I run MONICA on an HPC cluster?**

See the [Running on HPC clusters](../user_guide/advanced/hpc.md). The HPC guide assumes that you already understand MONICA configuration files and the basic producer-worker-consumer workflow.

Related documentation includes:

- [MONICA server](../user_guide/advanced/monica_server.md)
- [Rundeck](../user_guide/how_to_run/rundeck.md)
- [Singularity](../user_guide/advanced/singularity.md)

---

### Configuration and Parameters

**Where is MONICA's configuration file format documented?**

In MONICA 4 a simulation is one file in format 2, described in the Configuration section, starting with the [configuration overview](../user_guide/configuration/overview.md). Every parameter is in the [Parameter Reference](../parameters/overview.md); an editor with JSON Schema support completes and checks the file while you type.

MONICA 3's files (`sim.json`, `crop.json`, `site.json`) are described in the [MONICA 3 documentation](https://zalf-rpm.github.io/monica-documentation/3.7/).

A typical simulation also requires climate data.

**What is the difference between species and cultivar parameters?**

Species parameters define characteristics shared by the cultivars of a crop species. Examples include:

- photosynthetic pathway
- crop organ structure
- initial organ biomass
- root growth characteristics
- nitrogen concentration parameters

Cultivar parameters describe characteristics that may differ among cultivars or crop types within a species. Examples include:

- thermal time requirements
- vernalization and day-length requirements
- maximum assimilation rate
- biomass allocation
- heat and frost tolerance
- yield components

Cultivar parameters complement rather than replace the corresponding species parameters. A crop simulation normally requires both.

See:

- [Species parameters](../parameters/crop_parameters/species_parameters.md)
- [Cultivar parameters](../parameters/crop_parameters/cultivar_parameters.md)

**Where can I find previous MONICA releases?**

Published versions and their downloadable assets are available on the [MONICA Releases page](https://github.com/zalf-rpm/monica/releases).

The complete source code history is available through the repository's [tags](https://github.com/zalf-rpm/monica/tags) and commit history. When reporting results, record the exact MONICA version and parameter set revision used in the simulation.

---

## Getting Support

### Documentation

The official MONICA documentation is available at:
[https://zalf-rpm.github.io/monica-documentation/](https://zalf-rpm.github.io/monica-documentation/)

The source files for this documentation are maintained in the [monica-documentation repository](https://github.com/zalf-rpm/monica-documentation).

A legacy version of the documentation is preserved in the [GitLab MONICA documentation repository](https://gitlab.com/zalf-rpm/monica-docs/blob/master/Readme.md). Because this material may describe older MONICA versions, prefer the current documentation unless you are working with a legacy release.

---

### Mailing List & Google Group

The MONICA Google Group is available for discussions and questions:
[https://groups.google.com/g/zalf-rpm-monica](https://groups.google.com/g/zalf-rpm-monica)

Messages can be read publicly. Membership approval is required before posting.

When asking for help, include the MONICA version, operating system, execution method, relevant error messages, and a minimal example if possible.

---

### Bug Reports & Feature Requests

Use the [MONICA GitHub issue tracker](https://github.com/zalf-rpm/monica/issues) to report reproducible bugs, suggest improvements, or request features.

Before opening an issue, search the existing issues to see whether the problem has already been reported.

A useful bug report should include:

- MONICA version or Git commit
- parameter set version or Git commit
- operating system
- execution method, such as command line, Docker, or server
- minimal input files needed to reproduce the problem
- exact command or script used
- relevant logs and error messages
- expected and observed behavior

Do not include confidential or sensitive data in a public issue.

---

### Contributing

Contributions to MONICA are welcome. Use the GitHub pull-request workflow: [https://github.com/zalf-rpm/monica/pulls](https://github.com/zalf-rpm/monica/pulls)

Before beginning a substantial change, consider opening an issue to discuss the proposed implementation with the maintainers.

Contributions must be compatible with the **Mozilla Public License v2.0 (MPL-2.0)** under which MONICA is distributed.

Include appropriate tests and documentation when changing model behavior, configuration formats, or public interfaces.

---

### Contact

MONICA is developed and maintained by the Research Platform [**Simulation and Data Science**](https://www.zalf.de/en/struktur/pb4/Pages/default.aspx) and [**Model and Simulation Infrastructure**](https://www.zalf.de/en/struktur/cdp/mas/Pages/default.aspx) Service at the [**Leibniz Centre for Agricultural Landscape Research (ZALF)**](https://www.zalf.de/en/Pages/ZALF.aspx) in Müncheberg, Germany.

Use the following project channels:

- General questions and discussions: [MONICA Google Group](https://groups.google.com/g/zalf-rpm-monica)
- Bugs and feature requests: [GitHub issue tracker](https://github.com/zalf-rpm/monica/issues)
- Source code contributions: [GitHub pull requests](https://github.com/zalf-rpm/monica/pulls)

Authors:

- [Claas Nendel](https://www.zalf.de/en/ueber_uns/mitarbeiter/pages/Nendel_C.aspx)
- [Xenia Specka](https://www.zalf.de/en/ueber_uns/mitarbeiter/pages/Specka_X.aspx)
- [Michael Berg-Mohnicke](https://www.zalf.de/en/ueber_uns/mitarbeiter/pages/Berg_M.aspx)