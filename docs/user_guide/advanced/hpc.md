# Running Multiple MONICA Instances on HPC Clusters

On a cluster, MONICA runs as ZeroMQ servers (workers) that receive simulation requests through a proxy. Each `monica-zmq-server` runs one simulation at a time, so parallel execution means many worker processes - on one node or on many. The general server setup is explained in [MONICA servers](monica_server.md); this page is about putting it on a cluster.

---

## 1. What a node needs

MONICA 4's release programs are single, self-contained executables. On Linux they need nothing but glibc 2.28 or newer - no ZeroMQ, Cap'n Proto or C++ runtime libraries, no modules to load. Copy them to a shared folder and run them on any node:

```bash
mkdir -p /shared/apps/monica-<version>
cp monica-zmq-server_linux-x64_<version> /shared/apps/monica-<version>/monica-zmq-server
cp monica-zmq-proxy_linux-x64_<version>  /shared/apps/monica-<version>/monica-zmq-proxy
chmod +x /shared/apps/monica-<version>/*
```

(the single programs from the [releases page](https://github.com/zalf-rpm/monica/releases), or `bin/` of a [release package](../installation/release_packages.md)). Alternatively run the [Docker image with Singularity](singularity.md).

Workers also need:

- the parameters their requests include, on a shared filesystem, with `MONICA_PARAMETERS` pointing to them (or the requests carry their parameter sets inline or [by hash](monica_server.md#3-parameter-sets-by-hash));
- the climate files their requests name, at the same paths on every node (or the requests carry the weather inline).

---

## 2. Server modes

| Mode | Workers started with | Suits |
|------|----------------------|-------|
| Request-reply | `monica-zmq-server -s tcp://*:<port>` | a few servers addressed directly |
| Proxy (ROUTER/DEALER) | `monica-zmq-server -p tcp://<proxy>:5566` | request-reply clients, many workers |
| Pipeline with two proxies | `monica-zmq-server -i tcp://<proxy>:6677 -o tcp://<proxy>:7788` | producer-consumer workflows, many workers - the usual HPC setup |

All options: [`monica-zmq-server`](monica_server.md#monica-zmq-server-options), [`monica-zmq-proxy`](monica_server.md#monica-zmq-proxy-options), or `monica-zmq-server --help`.

---

## 3. Request-reply mode

```bash
monica-zmq-server -s tcp://*:6666
```

A client connects to `tcp://<server-hostname>:6666`; requests and results use the same socket. Several servers on one host need different ports (`-s tcp://*:6667`, ...), and the clients must spread their requests over them.

---

## 4. Proxy-based worker mode

The proxy's default sockets (ROUTER/DEALER) spread request-reply clients over workers:

```bash
monica-zmq-proxy --frontend-port 5555 --backend-port 5566
```

Clients connect to the frontend, `tcp://<proxy-hostname>:5555`. Each worker connects to the backend:

```bash
monica-zmq-server -p tcp://<proxy-hostname>:5566
```

Workers connect to the proxy; they bind nothing themselves, so any number can run on one node without port conflicts.

---

## 5. Pipeline mode with two proxies

The usual setup for large simulation runs: the producer sends requests to an input proxy, the workers take them from there and send their results to an output proxy, where the consumer collects them.

```bash
monica-zmq-proxy --pull-push-sockets --frontend-port 6666 --backend-port 6677     # input proxy
monica-zmq-proxy --pull-push-sockets --frontend-port 7788 --backend-port 7777     # output proxy
```

Each worker:

```bash
monica-zmq-server -i tcp://<proxy-hostname>:6677 -o tcp://<proxy-hostname>:7788
```

- the producer sends to `tcp://<proxy-hostname>:6666`,
- the consumer receives from `tcp://<proxy-hostname>:7777`.

The proxies can run for a long time while workers, producers and consumers come and go.

---

## 6. Workers through a scheduler

With SLURM, one task per worker:

```bash
srun --nodes=2 --ntasks-per-node=4 /shared/apps/monica-<version>/monica-zmq-server \
     --input-address tcp://<proxy-hostname>:6677 --output-address tcp://<proxy-hostname>:7788
```

or, in proxy (ROUTER/DEALER) mode:

```bash
srun --nodes=2 --ntasks-per-node=4 /shared/apps/monica-<version>/monica-zmq-server --proxy-address tcp://<proxy-hostname>:5566
```

A complete batch script for the workers:

```bash
#!/bin/bash
#SBATCH --job-name=monica_workers
#SBATCH --nodes=2
#SBATCH --ntasks-per-node=16
#SBATCH --time=24:00:00

export MONICA_PARAMETERS=/shared/data/monica-parameters
PROXY=<proxy-hostname>

srun /shared/apps/monica-<version>/monica-zmq-server \
     -i tcp://$PROXY:6677 -o tcp://$PROXY:7788
```

Adapt partitions, time limits and paths to your cluster.

---

## 7. Stopping workers

A worker stops when it receives the control message `finish` on its control socket. By default it subscribes to `tcp://localhost:8888`; `monica-zmq-proxy -c [PORT]` starts a control node next to a proxy. On a cluster it is usually simpler to end the SLURM job (`scancel <job-id>`).

---

## 8. Cluster checklist

- All nodes can resolve the proxy's hostname; use it (not `localhost`) for connections between nodes.
- The ports (6666, 6677, 7777, 7788 in the examples) are open between the nodes.
- `MONICA_PARAMETERS` and the climate files are available on every worker node at the same paths.
- Every worker runs the same MONICA version.
- The number of workers fits the cores and memory you asked the scheduler for.
- Producers that send the same parameter sets in every request can send them [by hash](monica_server.md#3-parameter-sets-by-hash) - but in a pipeline the producer doesn't see the workers' replies, so there the sets are best sent in full.

---

## 9. The Docker image's setup

The [Docker image](../how_to_run/docker.md) runs exactly the pipeline of section 5 in one container:

```bash
monica-zmq-proxy -pps -f 6666 -b 6677
monica-zmq-proxy -pps -f 7788 -b 7777
monica-zmq-server -i tcp://localhost:6677 -o tcp://localhost:7788 -c tcp://localhost:8899    # $monica_instances times
```

With [Singularity](singularity.md), the same image runs the proxies on one node and the workers on compute nodes.
