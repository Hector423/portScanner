#!/usr/bin/env python3
"""TCP connect scanner amb banner grabbing, concurrent via threads."""
import argparse
import socket
import time
import json
from concurrent.futures import ThreadPoolExecutor
GREEN = "\033[32m"
RESET = "\033[0m"

def parse_ports(spec: str) -> list[int]:
    ports: set[int] = set()
    for chunk in spec.split(","):
        if "-" in chunk:
            start, end = chunk.split("-")
            ports.update(range(int(start), int(end) + 1))
        else:
            ports.add(int(chunk))
    return sorted(ports)


def grab_banner(sock: socket.socket) -> str:
    try:
        sock.settimeout(1)
        return sock.recv(256).decode(errors="replace").strip()
    except OSError:
        return ""


def scan_port(host: str, port: int, timeout: float) -> tuple[int, str]:
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as sock:
        try:
            sock.settimeout(timeout)
            result = sock.connect_ex((host, port))
            if result == 0:
                return port, "open " + grab_banner(sock)
            else:
                return port, "closed"
        except socket.timeout:
            return port, "filtered"


def main() -> None:
    parser = argparse.ArgumentParser(description="Escàner de ports TCP connect")
    parser.add_argument("host")
    parser.add_argument("-p", "--ports", default="1-1024", help="ex: 22,80,443 o 1-1000")
    parser.add_argument("-t", "--timeout", type=float, default=0.5)
    parser.add_argument("-w", "--workers", type=int, default=200)
    parser.add_argument("--json", action="store_true")
    args = parser.parse_args()

    ports = parse_ports(args.ports)
    with ThreadPoolExecutor(max_workers=args.workers) as pool:
        tempsInici = time.time()
        comptPorts = 0
        futures = [pool.submit(scan_port, args.host, p, args.timeout) for p in ports]
        results = []
        for future in futures:
            port, status = future.result()
            if status.startswith("open"):
                comptPorts += 1
                if args.json:
                    results.append({"port": port, "status": status.strip()})
                else:
                    print(f"{GREEN}{port}{RESET}/tcp {status.strip()}")
        tempsFinal = time.time() - tempsInici
        if args.json:
            output = {
                "ports": results,
                "resum": {"oberts": comptPorts, "temps": round(tempsFinal, 2)},
            }
            print(json.dumps(output, indent=2))
        else:
            print(f"Número de ports oberts: {comptPorts}")
            print(f"Temps transcorregut: {tempsFinal:.2f}")


if __name__ == "__main__":
    main()
