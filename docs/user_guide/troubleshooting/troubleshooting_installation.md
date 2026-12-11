# Troubleshooting Common Installation and Setup Issues

This page covers common problems with MONICA 4's release packages, building from source, configuration files, the Python example scripts, Docker and HPC setups. MONICA's error messages usually say where the problem is - start with the exact message.

---

??? warning "Starting the programs"

    **Error:** `monica-run: command not found` (Linux) / `'monica-run' is not recognized as an internal or external command` (Windows)

    **Cause:** The program's folder isn't on `PATH`.

    **Fix:** Run it with its path, e.g. `../../bin/monica-run hohenfinow2.jsonc`, or add the package's `bin` folder to `PATH` ([release packages](../installation/release_packages.md#6-use-monica-from-anywhere-optional)). In PowerShell, a program in the current folder needs `.\` in front: `.\monica-run.exe`.

    ---

    **Error:** `Permission denied` when starting a program (Linux)

    **Cause:** The executable permission got lost, e.g. by unpacking with a tool that ignores it or by copying through a Windows share.

    **Fix:**

    ```bash
    chmod +x bin/*
    ```

    ---

    **Error:** `/lib64/libc.so.6: version 'GLIBC_2.28' not found` (Linux)

    **Cause:** The Linux programs need glibc 2.28 or newer: Debian 10, Ubuntu 18.10, RHEL/Rocky/Alma 8 or newer. Alpine Linux (musl) isn't supported.

    **Fix:** Use a newer system, the [Docker image](../how_to_run/docker.md) (or Singularity on a cluster), or [build MONICA](../installation/building.md) on the old system.

    ---

    **Error:** `Illegal instruction`

    **Cause:** The CPU has no FMA instructions (x86-64 CPUs from before about 2013).

    **Fix:** Use a newer machine. MONICA's mathematical functions need FMA.

    ---

    **Windows:** *"Windows protected your PC"* (SmartScreen)

    **Cause:** The programs aren't signed.

    **Fix:** Choose *More info → Run anyway* if the file comes from the [MONICA releases page](https://github.com/zalf-rpm/monica/releases). Some company virus scanners quarantine unknown executables; ask your IT to allow them.

??? warning "Configuration and parameters"

    MONICA checks a document before it runs anything, and names the place of each problem: the file with line and column for syntax errors, the path in the document (`site.latitude`, `library.crops.WW.species`) for everything else. To see what MONICA makes of a document, write the resolved version: `monica-run --resolved resolved.jsonc doc.jsonc`. An editor with the format 2 JSON Schema shows most problems while typing ([command line](../how_to_run/command_line.md#4-converting-and-inspecting)).

    ---

    **Error:** `Error parsing JSON (sim.json:2:26): a trailing comma isn't JSON - a .json file is strict JSON (comments, trailing commas and the like: name it .jsonc)`

    **Cause:** A syntax error at line 2, column 26 - here a trailing comma, or a comment, in a `.json` file.

    **Fix:** Fix the place the message names, or rename the file to `.jsonc`, which allows comments and trailing commas. Other common causes: a missing comma or bracket, a key twice in one object, straight quotes replaced by typographic ones (“ ”) by a word processor.

    ---

    **Error:** `format 2: site: unknown key 'latitud' - did you mean 'latitude'?`

    **Cause:** A misspelt or unknown name. Format 2 rejects names it doesn't know, so a typo doesn't silently leave a parameter at its default.

    **Fix:** Use the suggested name; every name is in the [parameter reference](../../parameters/format2_reference.md). Keys starting with `x-` are ignored on purpose - use them for your own notes or tools.

    ---

    **Warning:** `format 2: parameters.simulation: 'frost_kill_on' is the old name of 'use_frost_kill'`

    **Cause:** An older name - from MONICA 3, or from an earlier format 2 version.

    **Fix:** None needed, the value is used. To get rid of the warning, rename the key, or convert old files once: `monica-run --convert new.jsonc sim.json`.

    ---

    **Error:** `format 2: library.crops.WW.species: couldn't include '/path/to/monica-parameters/crops/wheet.json'`

    **Cause:** The included file doesn't exist: a typo, or the parameter directory isn't where MONICA looks. If the message shows `${MONICA_PARAMETERS}` literally (`couldn't include '${MONICA_PARAMETERS}/crops/wheat.json'`), the variable isn't set and MONICA found no `monica-parameters/` next to its `bin/` folder - typical for a program built from source.

    **Fix:** Check the file name, and set `MONICA_PARAMETERS` to the parameter directory:

    === "Linux"

        ```bash
        export MONICA_PARAMETERS=/path/to/monica-parameters
        ```

    === "Windows (cmd)"

        ```cmd
        set MONICA_PARAMETERS=C:\path\to\monica-parameters
        ```

    === "Windows (PowerShell)"

        ```powershell
        $env:MONICA_PARAMETERS = "C:\path\to\monica-parameters"
        ```

    ---

    **Error:** `format 2: site.latitude: 'kg' doesn't fit '°'` / `format 2: site.latitude: a number or [value, "unit"], not "52"`

    **Cause:** A value with a unit that can't be converted into the parameter's unit, or a value of the wrong type (here a text instead of a number).

    **Fix:** Give the number in the parameter's unit, or with a unit that fits: `[30, "cm"]` for a depth in m, `[80, "%"]` for a fraction. The [parameter reference](../../parameters/format2_reference.md) lists each parameter's unit.

??? warning "Climate data"

    **Error:** `Climate data error: Read timeseries data between 1991-01-01 and 1997-12-31 (2557 days) is incomplete. There are just 1 days in read dataset! The first missing day is 1991-01-02. (climate file short.csv)`

    **Cause:** The climate file doesn't cover the simulation period (`run.start` to `run.end`), or days are missing in between.

    **Fix:** Shorten the period (`-sd`, `-ed` or `run`), or complete the file.

    ---

    **Error:** a climate file can't be read, or a required element has no column

    **Cause:** Wrong separator, header lines or column names. MONICA needs a date, `tmin`, `tmax`, `precip` and `globrad` (or `sunhours`) per day.

    **Fix:** The message names the line, column and value, and lists how each column was mapped. Check `climate.csv` in the document - `separator`, `header_lines`, `columns` ([Run and climate](../configuration/run_and_climate.md)). Paths of climate files are relative to the document.

    ---

    **Warning:** `Climate data warning: tmin > tmax on 2 day(s), the first on 1991-10-28 - check the column mapping and units.`

    **Cause:** Implausible values: `tmin > tmax`, negative precipitation, radiation outside 0-50 MJ m-2, relative humidity outside 0-100 %. Often a sign of swapped columns or a wrong unit - or just a few bad days in measured data.

    **Fix:** Check the column mapping and units; the simulation runs anyway.

??? warning "Output"

    **Error:** `Error while opening output file "results/out.csv"`

    **Cause:** The file can't be written: no permission, or the file is open in a program that locks it (Excel on Windows).

    **Fix:** Close the file, or write elsewhere with `-o`. MONICA then writes the results to the console instead, so they are not lost - but the exit code is 0, so check the messages in scripts.

    ---

    **No output file appears**

    **Cause:** Without `"write_file": true` and `"file"` in the `output` section (and without `-o`), the results go to the console.

    **Fix:** Add `"write_file": true, "file": "sim-out.csv"` to the `output` section, or use `-o sim-out.csv`. A relative `output.file` is relative to the document, `-o` to the current folder.

??? warning "Building from source"

    **Error:** `pixi: command not found`

    **Fix:** Install [pixi](https://pixi.sh) and open a new shell ([Building from source](../installation/building.md#3-install-pixi)).

    ---

    **Error:** the build stops at a Cap'n Proto program (or `monica-run`) because the shim is missing

    **Cause:** The Cap'n Proto shim hasn't been built.

    **Fix:** Build it once with `pixi run capnp-shim` (needs `VCPKG_ROOT`, a clone of vcpkg), or build `monica-run` without Cap'n Proto: `pixi run build-plain`.

    ---

    **Error:** Windows: the link step fails, or no MSVC toolchain is found

    **Fix:** `pixi run check-msvc` shows what a build would use. Install Visual Studio (or its Build Tools) with *Desktop development with C++*, or fetch a portable toolchain with `pixi run setup-msvc -- --accept-license`.

    ---

    **Error:** submodule folders are empty (`mas_cpp_misc`, `odin/support/capnp`)

    **Fix:** `git submodule update --init --recursive`.

??? warning "Python and example scripts"

    Python isn't needed to run MONICA - only for scripts such as the [producer-consumer pipeline](../how_to_run/python_producer_consumer.md).

    **Error:** `ModuleNotFoundError: No module named 'zmq'` (or `'zalfmas_common'`, `'json5'`)

    **Fix:** Install the package into the environment that runs the script, using that environment's Python:

    ```bash
    python -m pip install pyzmq zalfmas-common
    python -c "import sys; print(sys.executable)"     # which Python is it?
    ```

    ---

    **Error:** `ImportError: cannot import name 'monica_format2'`

    **Cause:** zalfmas-common is too old.

    **Fix:** Install it from GitHub until a release contains it ([Python support](../installation/dependencies_and_python.md#zalfmas-common)).

    ---

    **Creating a fresh virtual environment**

    === "Linux"

        ```bash
        python3 -m venv monica-env
        source monica-env/bin/activate
        ```

    === "Windows (PowerShell)"

        ```powershell
        python -m venv monica-env
        .\monica-env\Scripts\Activate.ps1
        ```

    Remove an old environment only if it holds nothing else you need.

??? warning "Docker"

    **Error:** `docker: command not found`

    **Fix:** Install Docker ([docs.docker.com/get-docker](https://docs.docker.com/get-docker/)) and check it with `docker --version` and `docker info`.

    ---

    **Error:** building the image fails

    **Fix:** Build in the repository root with the submodules checked out: `docker build -f odin/Dockerfile -t zalfrpm/monica-odin .`. The build needs network access (it downloads Cap'n Proto and the Odin compiler) and a few GB of disk space.

    ---

    **Error:** the container stops right away, or the workers can't include parameter files

    **Fix:** Look at its output with `docker logs <container>`. Requests that include parameter files need the parameters in the container ([Docker: parameters and data](../how_to_run/docker.md#5-parameters-and-data)).

    ---

    **Error:** `port is already allocated` / port binding errors

    **Cause:** Another container or program uses the host port.

    **Fix:** Stop it (`docker ps`, `docker stop <container>`) or map the container's ports to other host ports, e.g. `-p 16666:6666 -p 17777:7777`, and let producer and consumer use those.

    ---

    **Error:** `permission denied` talking to the Docker daemon (Linux)

    **Fix:** Use your system's approved Docker setup or ask an administrator to add you to the `docker` group; log in again afterwards.

??? warning "ZeroMQ proxies and workers"

    **Error:** the producer sends, but no results arrive

    **Check:**

    - the proxies and workers are running (their console, `docker logs`),
    - producer and consumer use the right host and ports (6666 and 7777 in the standard setup),
    - the workers connect to the proxies' internal ports (6677 and 7788),
    - the proxies use PULL/PUSH sockets (`-pps`) in a pipeline,
    - firewalls allow the ports between the hosts,
    - the consumer waits for as many results as were sent.

    ---

    **Error:** results come back with errors

    The result's `errors` say what is wrong with the request, as `monica-run` would for a file. Run the same request with `monica-run` to look at it more closely: save it as a file and run `monica-run --resolved check.jsonc request.json`.

    ---

    **Incorrect proxy hostname**

    `localhost` only works when the proxy runs on the same host (or in the same container). On a cluster, use the proxy node's hostname.

??? warning "Singularity, SLURM and HPC"

    **Job remains pending:** `squeue -u "$USER"` and `scontrol show job <job-id>` show why - partition, CPUs, memory, account, priority or dependencies.

    **Worker can't connect to the proxy:** the proxy's hostname must be resolvable from the worker node, the proxy running, the ports open between the nodes. On a compute node, `localhost` is that node, not the proxy.

    **Bind paths:** the image must be readable from the compute nodes, the bound host folders must exist and be allowed by the site: `singularity exec -B /scratch:/scratch monica.sif ls -la /scratch`.

    **Parameters and climate files:** must be on a shared filesystem, at the same paths on every node ([HPC clusters](../advanced/hpc.md#1-what-a-node-needs)).

??? info "Useful information for a bug report"

    When reporting a problem, include:

    - `monica-run --version` (or `monica-zmq-server --version`),
    - the operating system and its version,
    - how MONICA was installed (release package, built from source, Docker, ...),
    - the complete command and the complete messages,
    - the document - best the resolved one (`monica-run --resolved resolved.jsonc doc.jsonc`), which contains everything MONICA read,
    - for Docker, Singularity or HPC: the container or job logs.

    Report problems on [GitHub](https://github.com/zalf-rpm/monica/issues).
