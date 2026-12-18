# Running MONICA in Docker

## 1. Overview

MONICA's Docker image runs a small MONICA cluster as a service:

- an input proxy, which receives simulation requests,
- a configurable number of MONICA workers (`monica-zmq-server`),
- an output proxy, which hands out the results.

It is meant for multi-core machines and servers where MONICA runs as a service for a [producer-consumer pipeline](https://zalf-rpm.github.io/monica-documentation/latest/user_guide/how_to_run/python_producer_consumer/index.md). For single simulations, `monica-run` from a [release package](https://zalf-rpm.github.io/monica-documentation/latest/user_guide/installation/release_packages/index.md) is simpler.

The MONICA 4 image is a drop-in replacement for the MONICA 3 image: the same Debian base, the same layout (`/run/monica`), the same environment variables, ports and Supervisor configuration. Clients don't need to change, and they may send format 2 requests as well as MONICA 3 requests ([MONICA servers](https://zalf-rpm.github.io/monica-documentation/latest/user_guide/advanced/monica_server/index.md)).

Which image?

The images published on Docker Hub as [`zalfrpm/monica-cluster`](https://hub.docker.com/r/zalfrpm/monica-cluster) are tagged by version: tags `4.x.y` contain MONICA 4, tags `3.x.y` MONICA 3. Everything below applies to both - replace `<image>` with `zalfrpm/monica-cluster:<version-tag>` or with the name of your own build (next section).

______________________________________________________________________

## 2. Requirements and building the image

Install Docker ([Docker Desktop](https://www.docker.com/products/docker-desktop) on Windows and macOS, Docker Engine from the distribution on Linux) and check it with `docker --version`.

Build the MONICA 4 image in the root of a MONICA clone with its submodules ([Building from source](https://zalf-rpm.github.io/monica-documentation/latest/user_guide/installation/building/#2-get-the-sources)):

```
docker build -f docker/Dockerfile -t zalfrpm/monica-cluster:local .
```

The build compiles Cap'n Proto, MONICA and the AMEI module plugin; it takes a few minutes the first time.

______________________________________________________________________

## 3. Ports

| Service                | Container port | Purpose                                       |
| ---------------------- | -------------- | --------------------------------------------- |
| Input proxy, frontend  | 6666           | producers send their requests here            |
| Output proxy, backend  | 7777           | consumers receive the results here            |
| Input proxy, backend   | 6677           | internal: the workers get their requests here |
| Output proxy, frontend | 7788           | internal: the workers send their results here |

Only 6666 and 7777 normally need to be published to the host.

______________________________________________________________________

## 4. Basic usage

```
docker run -p <host-input-port>:6666 -p <host-output-port>:7777 --env monica_instances=<number-of-workers> --rm --name <container-name> <image>
```

For example, a cluster with nine workers:

```
docker run -p 6666:6666 -p 7777:7777 --env monica_instances=9 --rm --name my-monica-cluster zalfrpm/monica-cluster:local
```

- input proxy at host port `6666`,
- output proxy at host port `7777`,
- nine MONICA workers,
- the container is called `my-monica-cluster`.

Choose `monica_instances` by the CPU cores and memory available: each worker runs one simulation at a time. More workers than cores don't make it faster.

For reproducible results use a fixed image (a version tag, or your own build) rather than `latest`.

______________________________________________________________________

## 5. Parameters and data

The image contains no parameter files: MONICA 4 has the soil tables it needs built in, and `MONICA_PARAMETERS` isn't set. Requests with all parameter sets inline (or [by hash](https://zalf-rpm.github.io/monica-documentation/latest/user_guide/advanced/monica_server/#3-parameter-sets-by-hash)) need nothing else. Requests that *include* parameter files (`{"include": "crops/wheat.json"}`) need the parameters in the container - mount a copy of [monica-parameters](https://github.com/zalf-rpm/monica-parameters) and point `MONICA_PARAMETERS` to it:

```
docker run -p 6666:6666 -p 7777:7777 \
  -v /path/to/monica-parameters:/monica-parameters:ro \
  --env MONICA_PARAMETERS=/monica-parameters \
  --env monica_instances=4 --rm --name my-monica-cluster zalfrpm/monica-cluster:local
```

Otherwise send the parameter sets inline in the request (as MONICA 3 clients usually do), or by hash ([MONICA servers](https://zalf-rpm.github.io/monica-documentation/latest/user_guide/advanced/monica_server/#3-parameter-sets-by-hash)).

Climate files named in a request must be readable inside the container. The image's data folder is `/monica_data` (`MONICA_WORK`); mount your climate data there, e.g. `-v /data/climate:/monica_data/climate-data:ro`, and use those paths in the requests - or send the climate data inline (`"climate": {"text": "..."}` in format 2).

______________________________________________________________________

## 6. Environment variables

| Variable                                                    | Default                       | Meaning                                                                                                                                                                                         |
| ----------------------------------------------------------- | ----------------------------- | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `monica_instances`                                          | `3`                           | number of MONICA workers                                                                                                                                                                        |
| `monica_producer_port`                                      | `6666`                        | input proxy frontend                                                                                                                                                                            |
| `monica_consumer_port`                                      | `7777`                        | output proxy backend                                                                                                                                                                            |
| `monica_intern_in_port`                                     | `6677`                        | input proxy backend (workers connect here)                                                                                                                                                      |
| `monica_intern_out_port`                                    | `7788`                        | output proxy frontend (workers send here)                                                                                                                                                       |
| `monica_proxy_in_host`, `monica_proxy_out_host`             | `localhost`                   | where the workers find the proxies (other hosts: see [Singularity](https://zalf-rpm.github.io/monica-documentation/latest/user_guide/advanced/singularity/index.md))                            |
| `monica_autostart_proxies`, `monica_autostart_worker`       | `true`                        | start the proxies / the workers                                                                                                                                                                 |
| `monica_auto_restart_proxies`, `monica_auto_restart_worker` | `true`                        | restart them if they stop                                                                                                                                                                       |
| `monica_proxy_out_mode`                                     | `-pps`                        | socket types of the output proxy                                                                                                                                                                |
| `MONICA_PARAMETERS`                                         | not set                       | the parameter directory for included parameter files (mount one, see above)                                                                                                                     |
| `MONICA_MODULE_PLUGINS`                                     | `/run/monica/plugins/amei.so` | MONICA 4: the AMEI modules' plugin library (experimental), loaded by every worker ([Modules](https://zalf-rpm.github.io/monica-documentation/latest/user_guide/configuration/modules/index.md)) |

______________________________________________________________________

## 7. Random or local-only host ports

To let Docker choose free host ports, give only the container ports, and look them up afterwards:

```
docker run -p 6666 -p 7777 --env monica_instances=9 --rm --name my-monica-cluster <image>
docker port my-monica-cluster
```

Docker publishes ports on all network interfaces. To accept requests only from the local machine, bind them to `127.0.0.1`:

```
docker run -p 127.0.0.1:6666:6666 -p 127.0.0.1:7777:7777 --env monica_instances=9 --rm --name my-monica-cluster <image>
```

Without `-p` the ports are not reachable from outside the container.

______________________________________________________________________

## 8. Running in the background, monitoring, stopping

Run detached with `-d`:

```
docker run -d -p 6666:6666 -p 7777:7777 --env monica_instances=9 --rm --name my-monica-cluster <image>
```

```
docker ps                               # running containers
docker logs -f my-monica-cluster        # the proxies' and workers' output
docker port my-monica-cluster           # the published ports
docker stop my-monica-cluster           # stop it
```

In the foreground, `Ctrl + C` stops the container. With `--rm`, Docker removes it when it stops; start it again with the same `docker run` command.

______________________________________________________________________

## 9. Pulling a published image

```
docker pull zalfrpm/monica-cluster:<version-tag>
```

The available tags are listed on [Docker Hub](https://hub.docker.com/r/zalfrpm/monica-cluster/tags).
