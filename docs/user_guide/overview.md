# User Guide

This guide explains how to install, configure, and run MONICA 4, from a single local simulation to distributed execution on a computing cluster.

!!! info "MONICA 3"
    This guide describes MONICA 4. MONICA 4 still runs the input files of MONICA 3 (`sim.json`, `crop.json`, `site.json`); they are described in the **[MONICA 3 documentation](https://zalf-rpm.github.io/monica-documentation/3.7/)**. To move such a simulation to the new format, see [Converting from MONICA 3](configuration/converting_from_monica_3.md).

## Choose where to start

### New in MONICA 4?

[What's new in MONICA 4](whats_new.md) summarizes the changes: the new input format, the new output possibilities, exchangeable process modules (experimental), and the release packages for Windows and Linux.

### Install MONICA

- [Release packages](installation/release_packages.md): unpack and run, on Windows and Linux - nothing to install.
- [Building from source](installation/building.md) if you want to change MONICA or need a build for another system.
- [Python support and dependencies](installation/dependencies_and_python.md) for the optional Python tools and examples.

### Choose a MONICA version

See [MONICA versions](versions.md) for the release history, Git tags, main changes, and compatibility guidance. For reproducible simulations, record the complete version together with the configuration, parameter data, and climate inputs used.

### Run MONICA

- [Command line](how_to_run/command_line.md): `monica-run` for a local simulation.
- [Docker](how_to_run/docker.md) for a container-based deployment.
- [Python producer-consumer pipeline](how_to_run/python_producer_consumer.md) for scripted or distributed workflows.
- [Rundeck](how_to_run/rundeck.md) for MONICA users with access to the ZALF Rundeck service.

### Configure a simulation

In MONICA 4 a simulation is one file in *format 2*: climate, site and soil, model parameters, crops and management, and outputs. Start with the [configuration overview](configuration/overview.md), then read the page for each part:

- [Run and climate](configuration/run_and_climate.md): the simulated period and the weather data.
- [Site and soil](configuration/site_and_soil.md): location, soil profile, groundwater.
- [Model parameters](configuration/parameters.md): MONICA's general parameters and its switches.
- [Library, rotations and worksteps](configuration/rotations_and_worksteps.md): crops, fertilizers, and the management.
- [Outputs](configuration/outputs.md): what is written, when, and where.
- [Modules (Crop2ML)](configuration/modules.md): other models for soil temperature and evapotranspiration (experimental).

Every parameter, its unit and its MONICA 3 name is in the [Parameter Reference](../parameters/overview.md).

### Run MONICA at scale

- [MONICA servers](advanced/monica_server.md): MONICA as a ZeroMQ or Cap'n Proto service.
- [HPC clusters](advanced/hpc.md): running many MONICA instances.
- [Singularity](advanced/singularity.md): containerized execution on HPC systems.

## Typical workflow

1. Download a release package and run the example simulation in `projects/Hohenfinow2-single-run`.
2. Read the configuration overview before adapting the example.
3. Change the site, crops, management, climate and outputs for your simulation. An editor with JSON Schema support (e.g. VS Code) checks and completes the file while you type.
4. Use `monica-run --resolved` to see exactly what MONICA runs.
5. Use the MONICA servers, Docker or an HPC workflow when scaling beyond local runs.

## Troubleshooting

If installation or execution fails, consult [Installation and setup issues](troubleshooting/troubleshooting_installation.md) for common causes and solutions.
