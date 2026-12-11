# Running MONICA with the Python producer-consumer pipeline

Many simulations - different sites, years, managements, climate scenarios - are usually not run one file at a time. Instead, a script (the **producer**) creates one request per simulation and sends it to a MONICA server; another script (the **consumer**) receives the results and writes or aggregates them. The server can be one `monica-zmq-server` or a cluster of them behind proxies ([MONICA servers](../advanced/monica_server.md), [Docker](docker.md), [HPC](../advanced/hpc.md)).

The release package contains a complete, small example: `projects/Hohenfinow2-producer-consumer/` ([on GitHub](https://github.com/zalf-rpm/monica/tree/simplify_copilot/installer/format2/projects/Hohenfinow2-producer-consumer)).

```mermaid
flowchart LR
    A["run-producer.py<br/><b>PUSH</b>"] -->|"requests<br/>tcp port 6666"| B["monica-zmq-server<br/><b>PULL</b> / <b>PUSH</b>"]
    B -->|"results<br/>tcp port 7777"| C["run-consumer.py<br/><b>PULL</b>"]
```

---

## 1. The example

```
Hohenfinow2-producer-consumer/
├── request-min.json           the request: winter wheat after winter wheat, in format 2
├── climate-min.csv            the weather, sent inline with the request
├── README.md
└── python/
    ├── run-producer.py        sends one request per sowing year
    ├── run-consumer.py        writes each result's output events as CSV files to python/out/
    ├── run_pipeline.sh / .cmd starts the server, the consumer and the producer; stops the server at the end
    ├── start_monica_server.sh / .cmd   only the server
    └── pyproject.toml         the Python dependencies (and a pixi task)
```

A request is a **format 2 document** - the same as a file for `monica-run` - with everything the server can't read itself inline. Here the producer puts the weather into the request as text (`"climate": {"text": "..."}`). Parameter sets the request *includes* (`{"include": "crops/wheat.json"}`) are read by the server from its parameter directory - in the release package, `monica-parameters/` next to `bin/`.

---

## 2. Requirements

- the release package (or your own build with `monica-zmq-server`),
- Python 3.11 or newer with `pyzmq` and `zalfmas-common` ([Python support](../installation/dependencies_and_python.md)).

---

## 3. Run the whole pipeline

=== "With pixi"

    ```bash
    cd projects/Hohenfinow2-producer-consumer/python
    pixi run pipeline
    ```

    pixi installs Python and the packages on first use.

=== "Linux"

    ```bash
    cd projects/Hohenfinow2-producer-consumer/python
    python3 -m venv .venv && source .venv/bin/activate
    pip install pyzmq zalfmas-common
    ./run_pipeline.sh 1991,1992,1993
    ```

=== "Windows"

    ```cmd
    cd projects\Hohenfinow2-producer-consumer\python
    python -m venv .venv
    .venv\Scripts\activate.bat
    pip install pyzmq zalfmas-common
    run_pipeline.cmd 1991,1992,1993
    ```

`run_pipeline` starts `monica-zmq-server` from the package's `bin/`, the consumer and the producer, and stops the server when the consumer has all results. The argument is the list of sowing years (default `1991,1992,1993`): the producer sends one request per year, each simulating one season, sown in autumn of that year and harvested the next summer.

The consumer writes one CSV file per result and output event to `python/out/`:

```
out/sowing_year-1991_crop.csv
out/sowing_year-1991_yearly.csv
out/sowing_year-1991_daily.csv
out/sowing_year-1992_crop.csv
...
```

---

## 4. Run the parts yourself

Each in a console of its own, in the `python/` folder:

=== "Linux"

    ```bash
    ./start_monica_server.sh
    python run-consumer.py count=3
    python run-producer.py years=1991,1992,1993
    ```

=== "Windows"

    ```cmd
    start_monica_server.cmd
    python run-consumer.py count=3
    python run-producer.py years=1991,1992,1993
    ```

The server is started with

```bash
monica-zmq-server -bi -i tcp://localhost:6666 -bo -o tcp://localhost:7777
```

- it *binds* (`-bi`) a PULL socket for requests on port 6666 and (`-bo`) a PUSH socket for results on port 7777,
- the producer and the consumer connect to these ports.

Stop it with `Ctrl + C` when you're done.

### The scripts' options

Both scripts take `name=value` arguments:

| Script | Option | Default | Meaning |
|--------|--------|---------|---------|
| `run-producer.py` | `server` | `localhost` | the host of the server (or input proxy) |
| | `port` | `6666` | its port |
| | `years` | (empty) | sowing years, e.g. `1991,1992`; empty: one request for the whole climate file |
| | `shared_id` | | a ZeroMQ routing id sent with each request (for a consumer with a DEALER socket) |
| `run-consumer.py` | `server` | `localhost` | the host of the server (or output proxy) |
| | `port` | `7777` | its port |
| | `count` | `1` | how many results to wait for |
| | `out` | `python/out` | the folder for the CSV files |
| | `shared_id` | | receive only the results with this routing id |

---

## 5. How the producer builds requests

The producer reads `request-min.json`, puts the weather in and sends one copy per year, changing only what differs:

```python
with open("request-min.json", encoding="utf-8") as f:
    request = json.load(f)
with open("climate-min.csv", encoding="utf-8") as f:
    request["climate"]["text"] = f.read()

for year in years:
    r = copy.deepcopy(request)
    r["run"] = {"start": f"{year}-01-01", "end": f"{year + 1}-09-30"}
    r["custom_id"] = {"sowing_year": year}
    socket.send_json(r)
```

- `custom_id` can be any JSON value. The server returns it with the result as `customId`, so the consumer knows which simulation a result belongs to - results don't necessarily arrive in the order the requests were sent.
- Everything else of a request can be changed the same way: the site and soil profile, the rotation, a cultivar parameter (`"override"`), the outputs. See [Configuration](../configuration/overview.md).
- Climate files instead of inline data: `"climate": {"files": ["/data/climate/site1.csv"], "csv": {...}}` - the paths must be readable by the server.
- To save sending the same parameter sets again and again, send them by hash ([parameter sets by hash](../advanced/monica_server.md#3-parameter-sets-by-hash)).

## 6. How the consumer reads results

A result is a JSON object:

```jsonc
{
  "type": "Output",
  "customId": {"sowing_year": 1991},
  "data": [                       // one entry per output event of the request
    {"origSpec": "\"crop\"", "outputIds": [...], "results": [...]},
    ...
  ],
  "errors": [],                   // a simulation that failed has errors and no data
  "warnings": []                  // e.g. an old parameter name in the request
}
```

The example request has `"rows_as_objects": true` in its `output` section, so each row of `results` is an object with the column names as keys. `zalfmas_common.model.monica_io` turns a section into CSV rows (`write_output_header_rows`, `write_output_obj`), which is what `run-consumer.py` does.

---

## 7. MONICA 3 requests

MONICA 3 producers build an `Env` request from sim.json, crop.json and site.json (`monica_io.create_env_json_from_json_config`). MONICA 4's servers still accept these, convert them and give the same results ([the servers' `--old-env` option](../advanced/monica_server.md#format-2-and-monica-3-requests)). The MONICA 3 example and its scripts are described in the [MONICA 3 documentation](https://zalf-rpm.github.io/monica-documentation/3.7/user_guide/how_to_run/python_producer_consumer/).

To turn a MONICA 3 request into a format 2 request, save it as a file and run `monica-run --resolved request.json env.json`.

---

## 8. Remote and distributed execution

The producer and consumer only need the host and ports of the server, so they can run on another machine:

```bash
python run-producer.py server=monica-server.example.org port=6666 years=1991,1992
python run-consumer.py server=monica-server.example.org port=7777 count=2
```

With a [Docker cluster](docker.md) or on an [HPC cluster](../advanced/hpc.md), the producer sends to the input proxy (port 6666) and the consumer receives from the output proxy (port 7777); the scripts don't change. Make sure the ports are reachable through firewalls.

---

## 9. Troubleshooting

**The producer runs, but the consumer receives nothing.** Check that the server is running (its console, or `docker logs`), that both scripts use the right host and ports, and that the consumer waits for as many results as were sent (`count`).

**A result has errors.** The consumer prints them; they name the part of the request that is wrong, e.g. `format 2: library.crops.WW.species: couldn't include '.../crops/wheet.json'`. An include that can't be read usually means the server's parameter directory isn't where you think: set `MONICA_PARAMETERS` for the server.

**`ModuleNotFoundError: No module named 'zmq'` / `'zalfmas_common'`.** Install the packages in the environment that runs the scripts ([Python support](../installation/dependencies_and_python.md)).

**Address already in use.** Another server (or a stopped one that hasn't released the port yet) uses port 6666 or 7777. Stop it, or use other ports for the server and both scripts.
