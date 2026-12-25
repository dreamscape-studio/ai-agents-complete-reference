#!/usr/bin/env python3
# ip_address_classify.py
# Source: original (written for this reference collection; not collected from an external project)
# Author: ai-agents-complete-reference contributors
# Licence: MIT
# Source URL: none (original work)
# Usage: python3 ip_address_classify.py --help
# Safety: local only; no network, no deletion, no external commands, no secrets;
#         writes only to an explicit --output path, otherwise prints to stdout.
"""Classify an IP address string (version, private/public, loopback). Offline.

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
        ip = ipaddress.ip_address(a.address.strip())
    except ValueError:
        raise SystemExit("error: not a valid IP address: %r" % a.address)
    labels = []
    for name, flag in [("private", ip.is_private), ("public/global", ip.is_global),
                       ("loopback", ip.is_loopback), ("link-local", ip.is_link_local),
                       ("multicast", ip.is_multicast), ("reserved", ip.is_reserved)]:
        if flag:
            labels.append(name)
    return "address: %s\nversion: IPv%d\nlabels: %s" % (ip, ip.version, ", ".join(labels) or "none")

def main():
    p = argparse.ArgumentParser(description='Classify an IP address string (version, private/public, loopback). Offline.')
    p.add_argument("address", help="IP address, e.g. 192.168.1.1 or ::1")
    p.add_argument("-o", "--output", help="Write result to this path instead of stdout")
    a = p.parse_args()
    emit(a, run(a))

if __name__ == "__main__":
    main()
