# portScanner

A TCP connect port scanner written in Python, with banner grabbing, threaded concurrency and JSON output. Built as a hands-on exercise in how port scanning actually works under the hood — sockets, timeouts and the difference between `open`, `closed` and `filtered` — rather than as a replacement for Nmap.

## Features

- **TCP connect scan** with `open` / `closed` / `filtered` detection.
- **Banner grabbing** on open ports (reads the service greeting, e.g. an SSH version string).
- **Concurrency** via `ThreadPoolExecutor` — configurable worker count.
- **Flexible port specs**: lists (`22,80,443`), ranges (`1-1000`) or a mix (`1-1024,8080`).
- **JSON output** with results and a summary, ready to pipe into other tools.
- **No dependencies** beyond the Python standard library.
- **Tests** covering port parsing and open/closed/filtered detection.

## Usage

```sh
python3 portscanner.py <host> [-p PORTS] [-t TIMEOUT] [-w WORKERS] [--json]
```

| Option | Description | Default |
| --- | --- | --- |
| `-p, --ports` | Ports to scan, e.g. `22,80,443` or `1-1000` | `1-1024` |
| `-t, --timeout` | Timeout per port, in seconds | `0.5` |
| `-w, --workers` | Concurrent threads | `200` |
| `--json` | Output JSON (`ports` + `resum`) instead of text | off |

### Example

```sh
$ python3 portscanner.py 127.0.0.1 -p 2223,80,443 --json
{
  "ports": [
    {
      "port": 2223,
      "status": "open SSH-2.0-OpenSSH_9.6"
    }
  ],
  "resum": {
    "oberts": 1,
    "temps": 0.0
  }
}
```

Text mode prints each open port with its banner, plus a summary with the open-port count and elapsed time.

## How it works

For each port, the scanner opens a TCP socket with `connect_ex`. A successful connection means `open`, and the scanner then reads up to 256 bytes to capture the service banner. An immediate refusal means `closed`; a timeout with no answer is reported as `filtered`, the classic sign of a firewall dropping packets. Ports are scanned concurrently with a thread pool, so a 1-1024 sweep finishes in seconds.

## Tests

```sh
python3 test_portscanner.py
```

The tests spin up a real local listener to verify open-port and banner detection, use a closed local port for the `closed` case, and mock a socket timeout for the `filtered` case.

## Limitations and roadmap

This is a learning tool, and it is honest about what it does not do yet: no SYN/UDP/FIN scans, no IPv6, no service fingerprinting beyond the raw banner, and no rate limiting. Planned improvements are tracked in [`coses_a_afegir.md`](coses_a_afegir.md), including SYN scanning with raw sockets, active banner probing for HTTP, TLS certificate inspection and CVE correlation.

## Authorised use

Only scan systems you own or have explicit permission to test.

---

Part of my offensive-security portfolio: [hector423.github.io](https://hector423.github.io/)
