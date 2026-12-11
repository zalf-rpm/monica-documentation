# Building MONICA from source

Most users don't need to build MONICA: the [release packages](release_packages.md) contain ready-to-run programs for Windows and Linux. Build it yourself to work on MONICA's code, to try a version that isn't released yet, or for a platform without a package.

MONICA 4 is written in [Odin](https://odin-lang.org). The build is driven by [pixi](https://pixi.sh), which brings every tool in a pinned version - Python, clang, CMake, Ninja, ZeroMQ - and downloads the pinned Odin compiler. The same commands work on Linux and Windows.

!!! note "MONICA 3"
    Building the C++ MONICA 3 with CMake, vcpkg and Visual Studio is described in the [MONICA 3 documentation](https://zalf-rpm.github.io/monica-documentation/3.7/user_guide/installation/windows_compilation/).

---

## 1. Ways to build

| Platform | Way | Command (in `odin/`) | Result | For |
|----------|-----|----------------------|--------|-----|
| Linux, Windows | pixi | `pixi run build` | all programs in `odin/build/` | everyday work |
| Linux, Windows | pixi, debug | `pixi run build-debug` | unoptimized, with debug information | a debugger |
| Linux, Windows | pixi, standalone | `pixi run build-standalone` | the five release programs as single, self-contained files | releases, servers, HPC |
| Linux, Windows | pixi, plain | `pixi run build-plain` | `monica-run` without Cap'n Proto | a quick build without vcpkg |
| Linux | Nix | `nix build .#monica-odin` (in the repository root) | `result/bin/` | a reproducible build |
| any | Docker | `docker build -f odin/Dockerfile -t zalfrpm/monica-odin .` (in the repository root) | an image | the server image ([Docker](../how_to_run/docker.md)) |

All of them build the programs from `odin/cmd/`:

| Program | What |
|---------|------|
| `monica-run` | runs a simulation from a file |
| `monica-zmq-server`, `monica-zmq-proxy` | the ZeroMQ server and proxy |
| `monica-capnp-server`, `monica-capnp-fbp-component` | the Cap'n Proto service and FBP component |
| `monica-module` | runs a swappable module (Crop2ML) on its own, without MONICA (experimental) ([Modules](../configuration/modules.md)) |

---

## 2. Get the sources

Clone MONICA with its git submodules (CORE-MATH for the mathematical functions, the Cap'n Proto shim):

```bash
git clone --recurse-submodules -b simplify_copilot https://github.com/zalf-rpm/monica.git
cd monica
```

In an existing clone, fetch the submodules with `git submodule update --init --recursive`.

For running simulations you also want the parameters:

```bash
git clone -b format2 https://github.com/zalf-rpm/monica-parameters.git
```

(The `format2` branch has the format 2 names; `master` has the MONICA 3 names, which MONICA 4 reads as well.)

---

## 3. Install pixi

Follow [pixi.sh](https://pixi.sh/latest/#installation):

=== "Linux"

    ```bash
    curl -fsSL https://pixi.sh/install.sh | sh
    ```

=== "Windows (PowerShell)"

    ```powershell
    powershell -ExecutionPolicy ByPass -c "irm -useb https://pixi.sh/install.ps1 | iex"
    ```

Open a new shell afterwards. All further commands run in the `odin/` folder of the clone; `pixi run <task>` sets up the environment on first use.

### Windows: an MSVC toolchain

On Windows, Odin needs the Microsoft linker and the Windows SDK libraries, which may not be redistributed and therefore can't come with pixi. If Visual Studio (or the *Build Tools for Visual Studio*) with *Desktop development with C++* is installed, nothing else is needed. Otherwise fetch a portable toolchain into `odin/msvc/` (this accepts Microsoft's license; don't redistribute it):

```powershell
pixi run setup-msvc -- --accept-license
```

`pixi run check-msvc` shows which toolchain a build will use.

---

## 4. The quick build: `monica-run` without Cap'n Proto

```bash
cd odin
pixi run build-plain
```

builds `odin/build/monica-run` (`monica-run.exe` on Windows) without the Cap'n Proto shim, so vcpkg isn't needed. Everything `monica-run` does works, except reading climate or soil data from Cap'n Proto services (sturdy refs), which then gives an error.

Check it:

```bash
./build/monica-run --version
export MONICA_PARAMETERS=/path/to/monica-parameters      # Windows: set MONICA_PARAMETERS=C:\path\to\monica-parameters
cd ../installer/format2/projects/Hohenfinow2-single-run
../../../../odin/build/monica-run hohenfinow2.jsonc
```

---

## 5. The full build: all programs

The Cap'n Proto programs (and `monica-run`'s sturdy refs) call Cap'n Proto's C++ library through a small C library, the *Cap'n Proto shim*. Cap'n Proto comes from [vcpkg](https://vcpkg.io), at the version pinned in `odin/versions.json`.

1. Clone and bootstrap vcpkg once (with its full history: the pinned baseline must be reachable):

    === "Linux"

        ```bash
        git clone https://github.com/microsoft/vcpkg ~/vcpkg
        ~/vcpkg/bootstrap-vcpkg.sh -disableMetrics
        export VCPKG_ROOT=~/vcpkg
        ```

    === "Windows (PowerShell)"

        ```powershell
        git clone https://github.com/microsoft/vcpkg C:\vcpkg
        C:\vcpkg\bootstrap-vcpkg.bat -disableMetrics
        $env:VCPKG_ROOT = "C:\vcpkg"
        ```

2. Build the shim, then the programs:

    ```bash
    pixi run capnp-shim       # once; the first time compiles Cap'n Proto (a few minutes)
    pixi run build            # all programs into odin/build/
    pixi run test             # the unit tests (optional)
    ```

The Cap'n Proto programs find the shim library (`libmas_capnp_dynamic_shim.so`, `mas_capnp_dynamic_shim.dll`) next to them in `odin/build/`. To build only some programs, name them: `pixi run build monica-run monica-zmq-server`.

### Standalone programs (as in the release packages)

```bash
pixi run capnp-shim-static     # the shim and ZeroMQ as static libraries (needs VCPKG_ROOT)
pixi run build-standalone      # monica-run, the ZeroMQ server and proxy, the Cap'n Proto server and FBP component
```

The programs then contain Cap'n Proto, the shim and ZeroMQ: single files that need nothing but the system's C library (on Linux glibc 2.28 or newer). `pixi run package --version <x> --parameters /path/to/monica-parameters` puts them into a release package like the downloadable one (`odin/build/dist/`); `--check` runs the examples in it afterwards.

---

## 6. Useful pixi tasks

| Task | Does |
|------|------|
| `pixi run build [programs]` | builds into `odin/build/`, optimized (`-o:speed`); `--opt <level>` for another level |
| `pixi run build-debug` | unoptimized, with debug information |
| `pixi run build-plain` | `monica-run` without Cap'n Proto |
| `pixi run capnp-shim` / `capnp-shim-static` | the Cap'n Proto shim, as a shared or a static library |
| `pixi run build-standalone` | the self-contained release programs |
| `pixi run package` | a release package from them |
| `pixi run test` | the unit tests |
| `pixi run clean` | removes `odin/build/` and the shim's build folders |
| `pixi run odin -- <args>` | the pinned Odin compiler, e.g. `pixi run odin -- version` |

---

## 7. Nix (Linux)

With [Nix](https://nixos.org) and flakes enabled, in the repository root:

```bash
nix build .#monica-odin      # or just: nix build
./result/bin/monica-run --version
```

Nix builds everything - Odin, ZeroMQ, Cap'n Proto, the shim, CORE-MATH - from pinned sources in a sandbox. `nix develop` gives a shell with the Odin compiler, its language server (`ols`), CMake, Ninja, clangd and debuggers, to go with the pixi build.

---

## 8. Docker

```bash
docker build -f odin/Dockerfile -t zalfrpm/monica-odin .
```

Run it in the repository root: the build needs `docker/` as well as `odin/`. It builds the checked-out sources (including the submodules) on Debian. How to run the image: [Running MONICA in Docker](../how_to_run/docker.md).

---

## 9. Things to know

- **CPU with FMA.** CORE-MATH, which MONICA uses for every exponential, logarithm, power, ..., is built with FMA instructions, so the programs need an x86-64 CPU from about 2013 on.
- **The same results everywhere.** MONICA's own code is built without fast-math and without FMA contraction, and every transcendental function comes from CORE-MATH (correctly rounded). So a simulation gives the same numbers on Linux and Windows, optimized and unoptimized - and the same as MONICA 3 (the C++ version), which the project's CI checks on every change.
- **Pinned versions.** The Odin compiler, ZeroMQ, Cap'n Proto and vcpkg's baseline are pinned in `odin/versions.json`; pixi's tools in `odin/pixi.lock`.
- **More detail** for developers: [how-to-build.md](https://github.com/zalf-rpm/monica/blob/simplify_copilot/odin/how-to-build.md) in the repository.
