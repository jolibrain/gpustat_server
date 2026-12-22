# gpustat_server

Serves a JSON summary of [gpustat](https://github.com/wookayin/gpustat) as a
REST service on the given host and port.

## Installation

```
pip install git+https://github.com/jolibrain/gpustat_server
```

## Usage

```
python -m gpustat_server [--host (default: localhost)] [--port (default: 12345)]
```

## Monitoring a shared host

Use `--metrics-only` to return query time and device metrics (including GPU
UUIDs) without hostname or process details. This still reports aggregate load
across all users. By default the full gpustat response is preserved.

On a private network, pass `--allow-source 192.0.2.1` for each permitted
proxy IP. This checks the direct peer, ignoring forwarded headers. Without
this option any reachable client can query the service. Bind only to a
trusted interface. The server provides no TLS or user authentication.

Build a local image with `docker build -t gpustat-server:metrics .`.
The Dockerfile layers this checkout over the pinned Jolibrain NVIDIA image.
Run the CPU-only tests with `python3 -m unittest test_server` after installing
the package dependencies.
