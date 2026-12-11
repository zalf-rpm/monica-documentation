# Python Support and Dependencies

MONICA's programs don't need Python: `monica-run` and the servers are self-contained executables ([release packages](release_packages.md)). Python is used *around* MONICA - to generate many simulations, send them to a MONICA server and collect the results, or to read and write MONICA's input files from scripts. Which packages you need depends on the workflow.

---

## 1. A Python environment

Python 3.11 or newer is recommended (the examples are tested with it). Use a virtual environment per project:

=== "Linux"

    ```bash
    python3 -m venv monica-env
    source monica-env/bin/activate
    ```

=== "Windows (cmd)"

    ```cmd
    python -m venv monica-env
    monica-env\Scripts\activate.bat
    ```

=== "Windows (PowerShell)"

    ```powershell
    python -m venv monica-env
    .\monica-env\Scripts\Activate.ps1
    ```

Alternatively, [pixi](https://pixi.sh) manages Python and the packages per project: the producer-consumer example has a `pyproject.toml` with a pixi task, so `pixi run pipeline` in its `python/` folder installs everything it needs on first use.

---

## 2. Packages by workflow

| Workflow | Packages | Install |
|----------|----------|---------|
| Sending requests to a ZeroMQ server ([producer-consumer](../how_to_run/python_producer_consumer.md)) | `pyzmq` | `python -m pip install pyzmq` |
| Writing a server's results as CSV, creating MONICA 3 requests | `zalfmas-common` (`zalfmas_common.model.monica_io`) | `python -m pip install zalfmas-common` |
| Format 2 requests with parameter sets by hash | `zalfmas-common` (`zalfmas_common.model.monica_format2`) | see below |
| Reading `.jsonc` files (format 2 documents with comments) | `json5` or `pyjson5` | `python -m pip install json5` |
| The Cap'n Proto service, sturdy refs | `pycapnp`, `zalfmas-common`, the schemas of [mas_capnproto_schemas](https://github.com/zalf-rpm/mas_capnproto_schemas) | `python -m pip install pycapnp zalfmas-common` |
| Auxiliary scripts with arrays | `numpy` | `python -m pip install numpy` |

### zalfmas-common

[zalfmas-common](https://github.com/zalf-rpm/mas_python_common) is the Python package of ZALF's Model and Simulation Infrastructure. For MONICA it has

- `zalfmas_common.model.monica_io`: writes a server's results as CSV rows (`write_output_header_rows`, `write_output_obj`), and creates a MONICA 3 request (`create_env_json_from_json_config`) from sim.json, crop.json and site.json;
- `zalfmas_common.model.monica_format2`: format 2 requests with the parameter sets by content hash - the hash MONICA's servers use (`set_hash`) and `SetsByHash`, which sends sets the server already has by hash and resends them in full when the server asks for them ([MONICA servers](../advanced/monica_server.md#3-parameter-sets-by-hash)):

    ```python
    from zalfmas_common.model.monica_format2 import SetsByHash

    sets = SetsByHash()                            # one per server
    reply = sets.send(request, send)               # send: a function request dict -> reply dict
    reply = await sets.send_async(request, send)   # with an async send (Cap'n Proto)
    ```

!!! note
    `monica_format2` is newer than zalfmas-common 0.1.49, the latest release at the time of writing. Until a release contains it, install zalfmas-common from GitHub:

    ```bash
    python -m pip install "git+https://github.com/zalf-rpm/mas_python_common.git"
    ```

### Reading and writing format 2 files

A format 2 document named `.jsonc` may contain comments (`// ...`, `/* ... */`) and trailing commas. Python's `json` module can't read those; `json5` can:

```python
import json5

with open("hohenfinow2.jsonc", encoding="utf-8") as f:
    doc = json5.load(f)
doc["run"]["end"] = "1995-12-31"
```

A server request is plain JSON: build it as a dict and send it with `socket.send_json(request)` (pyzmq). A document written by `monica-run --resolved` has no comments, so Python's `json` module reads it.

---

## 3. Checking the installation

Check the packages your workflow needs:

```bash
python -c "import zmq; print('pyzmq', zmq.__version__)"
python -c "import zalfmas_common.model.monica_io; print('zalfmas-common ok')"
python -c "import zalfmas_common.model.monica_format2; print('monica_format2 ok')"
python -c "import json5; print('json5 ok')"
python -c "import capnp; print('pycapnp ok')"
```

and MONICA itself:

```bash
monica-run --version
monica-zmq-server --version
```

`monica-zmq-server --version` also prints the ZeroMQ version it contains.

---

## 4. Updating packages

Update only what your workflow uses, and keep the versions that worked for a project (e.g. `python -m pip freeze > requirements.txt`): the MAS packages may change between versions.

```bash
python -m pip install --upgrade pyzmq zalfmas-common
```
