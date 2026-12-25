#!/usr/bin/env python3
# cidr_subnet_calculator.py
# Source: original (written for this reference collection; not collected from an external project)
# Author: ai-agents-complete-reference contributors
# Licence: MIT
# Source URL: none (original work)
# Usage: python3 cidr_subnet_calculator.py --help
# Safety: local only; no network, no deletion, no external commands, no secrets;
#         writes only to an explicit --output path, otherwise prints to stdout.
"""Subnet facts for a CIDR range such as 192.168.1.0/24 (offline).

Safety: reads local input only, makes no network calls, runs no external
commands, asks for no secrets, and writes only when --output is given.
"""
import argparse, sys
from pathlib import Path
import ipaddress

def emit(args, out):
    if not out.endswith("\n"):
        out += "\n"
    if getattr(args, "output", None):
        Path(args.output).write_text(out, encoding="utf-8")
    else:
        sys.stdout.write(out)

def run(a):
    try:
        net = ipaddress.ip_network(a.cidr.strip(), strict=False)
    except ValueError as e:
        raise SystemExit("error: invalid CIDR: %s" % e)
    hosts = list(net.hosts())
    lines = ["network: %s" % net.network_address, "broadcast: %s" % net.broadcast_address,
             "netmask: %s" % net.netmask, "prefix: /%d" % net.prefixlen,
             "total_addresses: %d" % net.num_addresses,
             "usable_hosts: %d" % len(hosts)]
    if hosts:
        lines.append("first_host: %s" % hosts[0])
        lines.append("last_host: %s" % hosts[-1])
    return "\n".join(lines)

def main():
    p = argparse.ArgumentParser(description='Subnet facts for a CIDR range such as 192.168.1.0/24 (offline).')
    p.add_argument("cidr", help="CIDR range, e.g. 192.168.1.0/24")
    p.add_argument("-o", "--output", help="Write result to this path instead of stdout")
    a = p.parse_args()
    emit(a, run(a))

if __name__ == "__main__":
    main()
