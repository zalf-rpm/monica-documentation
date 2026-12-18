# MONICA servers

Besides `monica-run`, which runs a simulation from a file, MONICA can run as a **server**: it waits for simulation requests, runs them and sends back the results. That is how large numbers of simulations are run - from a [producer-consumer pipeline](https://zalf-rpm.github.io/monica-documentation/latest/user_guide/how_to_run/python_producer_consumer/index.md), in [Docker](https://zalf-rpm.github.io/monica-documentation/latest/user_guide/how_to_run/docker/index.md) or on an [HPC cluster](https://zalf-rpm.github.io/monica-documentation/latest/user_guide/advanced/hpc/index.md).

| Program                      | What                                                                     |
| ---------------------------- | ------------------------------------------------------------------------ |
| `monica-zmq-server`          | MONICA as a [ZeroMQ](https://zeromq.org) server (JSON messages)          |
| `monica-zmq-proxy`           | distributes requests over many ZeroMQ servers and collects their results |
| `monica-capnp-server`        | MONICA as a [Cap'n Proto](https://capnproto.org) service                 |
| `monica-capnp-fbp-component` | MONICA as a component of a flow-based programming (FBP) pipeline         |

All of them run the same MONICA as `monica-run`, with the same results.

______________________________________________________________________

## 1. Requests and replies

### Format 2 and MONICA 3 requests

A request is a **format 2 document** - the same as a file for `monica-run` ([Configuration](https://zalf-rpm.github.io/monica-documentation/latest/user_guide/configuration/overview/index.md)) - with everything the server can't read itself inline: the weather as `"climate": {"text": "..."}` or `"data"`, or climate files the server can read. Parameter sets the request *includes* (`{"include": "crops/wheat.json"}`) the server reads from its own parameter directory (`MONICA_PARAMETERS`).

Two keys exist only for servers:

| Key         | Meaning                                                                                                                                                                        |
| ----------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ |
| `custom_id` | any JSON value; returned with the result as `customId`, so a consumer knows which simulation a result belongs to. `{"nodata": true}` (ZeroMQ) returns at once without running. |
| `shared_id` | (ZeroMQ) a routing id, sent ahead of the result as a message frame - for consumers with a DEALER socket that only want their own results                                       |

MONICA 3's requests (`"type": "Env"`, with `customId` and `sharedId`) still work: the server converts them and gives the same results. The option `--old-env` phases them out without changing the clients at once:

| Option             | Effect                                                    |
| ------------------ | --------------------------------------------------------- |
| `--old-env accept` | (default) MONICA 3 requests are converted and run         |
| `--old-env warn`   | they are converted and run, with a warning in each result |
| `--old-env reject` | they are refused with an error                            |

`monica-run resolve env.json request.json` turns a MONICA 3 request saved as a file into a format 2 request (keeping its `custom_id`).

### Results

```
{
  "type": "Output",
  "customId": {"sowing_year": 1991},
  "data": [                         // one entry per output event of the request
    {"origSpec": "\"crop\"", "outputIds": [...], "results": [...]}
  ],
  "errors": [],                     // a failed simulation: its errors, no data
  "warnings": []                    // e.g. old parameter names in the request
}
```

With `"rows_as_objects": true` in the request's `output` section, each row of `results` is an object keyed by column name; otherwise `results` has one list per column. `zalfmas_common.model.monica_io` writes them as CSV ([Python support](https://zalf-rpm.github.io/monica-documentation/latest/user_guide/installation/dependencies_and_python/index.md)).

______________________________________________________________________

## 2. ZeroMQ

[ZeroMQ](https://zeromq.org/) is a messaging library for many languages. MONICA's ZeroMQ server exchanges JSON messages: it receives a request, runs it, sends the result and waits for the next one. One `monica-zmq-server` runs one simulation at a time; to use several cores, start several servers (workers).

### Addresses and socket roles

ZeroMQ addresses look like `transport://host:port`, e.g. `tcp://my-domain.example:6666`. A process that *provides* an endpoint **binds** it; `tcp://*:6666` binds on all network interfaces. A process that uses it **connects** to a concrete host: `tcp://localhost:6666`. A wildcard address (`tcp://*:...`) can only be bound, never connected to.

Both sides must also use matching socket types: REQ/REP for request-reply, PUSH/PULL for a pipeline, ROUTER/DEALER for proxies. ZeroMQ queues messages until a connection exists, so the order in which processes start doesn't matter much.

### `monica-zmq-server` options

| Option           | Long option                          | Default                | Description                                                                                                                             |
| ---------------- | ------------------------------------ | ---------------------- | --------------------------------------------------------------------------------------------------------------------------------------- |
| `-h`             | `--help`                             |                        | show the options                                                                                                                        |
| `-v`             | `--version`                          |                        | show MONICA's and ZeroMQ's versions                                                                                                     |
|                  | `--log LEVEL`                        | `warning`              | what the server says on standard error: `debug`, `info`, `warning`, `error`; a request's warnings also go into its reply (`"warnings"`) |
| `-d`             | `--debug`                            | off                    | `--log debug`                                                                                                                           |
| `-s [ADDRESS]`   | `--serve-address`                    | `tcp://*:6666`         | request-reply mode: bind a REP socket                                                                                                   |
| `-p [ADDRESSES]` | `--proxy-address`                    | `tcp://localhost:6666` | worker mode: connect to a proxy's backend (several addresses separated by commas)                                                       |
| `-i ADDRESSES`   | `--input-address`                    | `tcp://localhost:6666` | pipeline mode: where requests come from                                                                                                 |
| `-bi` / `-ci`    | `--bind-input` / `--connect-input`   | connect                | bind or connect the input socket                                                                                                        |
| `-o ADDRESSES`   | `--output-address`                   | `tcp://localhost:7777` | pipeline mode: where results go (PUSH socket)                                                                                           |
| `-or ADDRESSES`  | `--router-output-address`            |                        | pipeline mode: results through a ROUTER socket                                                                                          |
| `-bo` / `-co`    | `--bind-output` / `--connect-output` | connect                | bind or connect the output socket                                                                                                       |
| `-c ADDRESS`     | `--control-address`                  | `tcp://localhost:8888` | subscribe to control messages (`finish` stops the server)                                                                               |
|                  | `--old-env accept\|warn\|reject`     | `accept`               | MONICA 3 requests: convert, convert with a warning, or refuse                                                                           |
|                  | `--set-cache-mb N`                   | `64`                   | memory for parameter sets sent by hash; `0`: no cache                                                                                   |

### Request-reply mode: one server

```
monica-zmq-server -s                       # binds tcp://*:6666
monica-zmq-server -s tcp://*:5555          # another port
```

A client connects a REQ socket to `tcp://<server>:6666`, sends a request and waits for its result. Several servers on one host need different ports, and the client must spread the requests over them itself.

### Pipeline mode: separate sockets for requests and results

```
monica-zmq-server -bi -i tcp://*:6666 -bo -o tcp://*:7777
```

- `-bi -i tcp://*:6666`: bind a PULL socket for requests on port 6666,
- `-bo -o tcp://*:7777`: bind a PUSH socket for results on port 7777.

A producer connects a PUSH socket to port 6666, a consumer a PULL socket to port 7777. The [producer-consumer example](https://zalf-rpm.github.io/monica-documentation/latest/user_guide/how_to_run/python_producer_consumer/index.md) works like this.

The server can also *connect* to endpoints that another process binds (e.g. proxies):

```
monica-zmq-server -ci -i tcp://proxy-host:6677 -co -o tcp://proxy-host:7788
```

(`-ci` and `-co` are the defaults; connect addresses must name a host, not `*`.)

### Many servers behind proxies

`monica-zmq-proxy` binds a *frontend* and a *backend* port and passes messages between them. With two proxies, any number of workers can be started and stopped while producers and consumers keep their addresses:

```
flowchart LR
    P(["Producer<br/>PUSH"]) -->|"connect :6666"| IP["Input proxy<br/>frontend 6666 / backend 6677"]
    IP -->|"connect :6677"| W1["Worker 1"]
    IP --> W2["Worker 2"]
    IP --> WN["Worker n"]
    W1 -->|"connect :7788"| OP["Output proxy<br/>frontend 7788 / backend 7777"]
    W2 --> OP
    WN --> OP
    OP -->|"connect :7777"| C(["Consumer<br/>PULL"])
```

```
monica-zmq-proxy -pps -f 6666 -b 6677                               # input proxy
monica-zmq-proxy -pps -f 7788 -b 7777                               # output proxy
monica-zmq-server -i tcp://proxy-host:6677 -o tcp://proxy-host:7788   # each worker
```

`-pps` (`--pull-push-sockets`) makes the proxy use PULL/PUSH sockets, as this topology needs. This is the setup of the [Docker image](https://zalf-rpm.github.io/monica-documentation/latest/user_guide/how_to_run/docker/index.md) and of the [HPC setup](https://zalf-rpm.github.io/monica-documentation/latest/user_guide/advanced/hpc/index.md).

The proxy's default sockets are ROUTER/DEALER, for request-reply clients spread over workers: clients send REQ requests to the frontend (default port 5555), workers connect with `-p`:

```
monica-zmq-proxy                                    # frontend 5555, backend 5566
monica-zmq-server -p tcp://proxy-host:5566          # each worker
```

### `monica-zmq-proxy` options

| Option      | Long option              | Default  | Description                            |
| ----------- | ------------------------ | -------- | -------------------------------------- |
| `-h`        | `--help`                 |          | show the options                       |
| `-v`        | `--version`              |          | show the version                       |
| `-pps`      | `--pull-push-sockets`    |          | PULL/PUSH sockets for frontend/backend |
| `-prs`      | `--pull-router-sockets`  |          | PULL/ROUTER sockets                    |
| `-fst TYPE` | `--frontend-socket-type` | `ROUTER` | frontend socket type                   |
| `-bst TYPE` | `--backend-type`         | `DEALER` | backend socket type                    |
| `-f PORT`   | `--frontend-port`        | `5555`   | frontend port                          |
| `-b PORT`   | `--backend-port`         | `5566`   | backend port                           |
| `-c [PORT]` | `--start-control-node`   | `8888`   | start a control node on this port      |
| `-d`        | `--debug`                |          | debug output                           |
| `-p`        | `--pipeline-ports`       |          | deprecated; the same as `-pps`         |

______________________________________________________________________

## 3. Parameter sets by hash

Most of a request is parameter sets that are the same in every request: the soil profile, the general parameters, the crops. Any of them - a set in `parameters`, `site.soil_profile` (the whole list or a layer), a crop's `species`, `cultivar` or `residue`, a fertilizer - may be sent as its hash instead:

```
{"sha256": "<hash>"}                              // the set the server already has
{"sha256": "<hash>", "override": {...}}           // with some values changed
```

The hash is the SHA-256 of the set's canonical JSON text (keys sorted, `", "` and `": "` as separators, numbers and strings written in a fixed way).

The server keeps every set it receives in full, by its hash, in one cache for all requests (it computes the hashes itself, so a hash always means the same content). The cache is limited by `--set-cache-mb N` (default 64 MB, `0`: none); the least recently used sets are dropped first. A request with a hash the server doesn't have isn't run - the result has an error and lists the missing hashes:

```
{"type": "Output", "customId": ..., "errors": [...], "unknown_hashes": ["5ae2..."]}
```

and the client sends the request again with those sets in full. `zalfmas_common.model.monica_format2.SetsByHash` does all of this for a client ([Python support](https://zalf-rpm.github.io/monica-documentation/latest/user_guide/installation/dependencies_and_python/#zalfmas-common)):

```
from zalfmas_common.model.monica_format2 import SetsByHash

sets = SetsByHash()                 # one per server
def send(request):                  # request dict -> reply dict, e.g. over a REQ socket
    socket.send_json(request)
    return socket.recv_json()
reply = sets.send(request, send)
```

Each server - each worker behind a proxy - has its own cache, so behind a proxy a request may reach a worker that doesn't know the sets yet and is sent twice. In a pipeline, where results go to another process, the producer never sees `unknown_hashes`: send the sets in full there. For the Hohenfinow2 example request this saves about 70 % (15.8 KB in full, 4.6 KB by hash). `monica-run` has no cache: a set by hash is an error there.

______________________________________________________________________

## 4. Climate and soil from Cap'n Proto services

Instead of carrying the data, a request can name Cap'n Proto services (by *sturdy ref*) to read the weather and the soil profile from:

```
"climate": {"capnp": "capnp://<vat id>@host:port/<token>"},   // or a list of them
"site": {"soil_profile": "capnp://host:port", ...}
```

The ZeroMQ and Cap'n Proto servers, the FBP component and `monica-run` connect to the service, restore the token (without a token, the service is the connection's bootstrap capability) and read a climate `TimeSeries` or a soil `Profile`. Climate from services can be combined with `climate.files`: the services' data is merged in and wins on days both have. MONICA 3 requests do the same with a `capnp://...` in `pathToClimateCSV` and as `SoilProfileParameters`. A service that can't be reached is an error in the result.

______________________________________________________________________

## 5. The Cap'n Proto server

```
monica-capnp-server [options]
```

| Option                           | Default     | Description                                                                                             |
| -------------------------------- | ----------- | ------------------------------------------------------------------------------------------------------- |
| `--help`                         |             | show the options (`-h` is `--host`!)                                                                    |
| `-v`, `--version`                |             | show the version                                                                                        |
| `--log LEVEL`                    | `warning`   | as for the ZeroMQ server                                                                                |
| `-d`, `--debug`                  |             | `--log debug`                                                                                           |
| `-n`, `--name NAME`              |             | the service's name                                                                                      |
| `--description TEXT`             |             | the service's description                                                                               |
| `-h`, `--host HOST`              | `localhost` | host or IP address to bind to                                                                           |
| `-p`, `--port PORT`              | `6666`      | port; `0` picks a free one                                                                              |
| `-t`, `--srt TOKEN`              | a new UUID  | a fixed sturdy ref token                                                                                |
| `--serve-as-bootstrap`           |             | serve MONICA itself as the bootstrap capability: clients connect to `capnp://host:port` without a token |
| `--output_srs`                   |             | print the sturdy ref clients should connect to                                                          |
| `--schemas DIR`                  | built in    | other Cap'n Proto schemas than the built-in ones                                                        |
| `--old-env accept\|warn\|reject` | `accept`    | MONICA 3 requests: as for the ZeroMQ server                                                             |
| `--set-cache-mb N`               | `64`        | the parameter set cache, as for the ZeroMQ server                                                       |

```
$ monica-capnp-server -p 6666 --output_srs
monicaSR=capnp://localhost:6666/6b88cd98-f250-493e-8c6c-9433ae1dac73
```

A client restores the token through the server's Restorer and calls `run` with the request as JSON text (`env.rest`, a `StructuredText` of type `json`); the result comes back the same way. The schemas are those of [mas_capnproto_schemas](https://github.com/zalf-rpm/mas_capnproto_schemas) (`model/model.capnp`); they are built into the server, so no schema files are needed. In Python, `pycapnp` and `zalfmas_common` connect to sturdy refs.

The C++ server's options for registering with a MAS service registry (`--registrar_sr`, `--reg_name`, ...) are accepted but have no effect.

### The FBP component

`monica-capnp-fbp-component` is MONICA as a component of a flow-based pipeline of ZALF's MAS infrastructure: it reads requests (`Env`) from its `env` input port, runs them, and writes the results (JSON text) to its `result` output port.

```
monica-capnp-fbp-component -O                       # its description and default configuration (JSON)
monica-capnp-fbp-component --env_in_sr <SR> --result_out_sr <SR> [--config_in_sr <SR>]
```

or with a single sturdy ref to a port-infos reader as the argument, as the MAS FBP runtime starts components. The configuration (`conf` port) can take the request from an attribute (`from_attr`), send the result in one (`to_attr`), or use an external MONICA service (`monica_sr`).

______________________________________________________________________

## 6. Running many servers

- [Docker](https://zalf-rpm.github.io/monica-documentation/latest/user_guide/how_to_run/docker/index.md): proxies and workers in one container.
- [HPC clusters](https://zalf-rpm.github.io/monica-documentation/latest/user_guide/advanced/hpc/index.md) and [Singularity](https://zalf-rpm.github.io/monica-documentation/latest/user_guide/advanced/singularity/index.md): proxies on one node, workers on compute nodes.
- [Rundeck](https://zalf-rpm.github.io/monica-documentation/latest/user_guide/how_to_run/rundeck/index.md) (ZALF): the cluster setup from a web form.

For more about ZeroMQ, see the [ZeroMQ guide](https://zguide.zeromq.org/).
