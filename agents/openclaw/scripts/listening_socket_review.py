#!/usr/bin/env python3
"""Review saved listening-socket output for broad exposure.

Feed it a text file captured from your OS socket listing (for example the
output of a listening-ports command saved to a file). It classifies bind
addresses as loopback, specific, or all-interfaces. It runs no commands
and opens no sockets itself.
"""
import argparse, re, sys

ADDR = re.compile(r"(\d{1,3}(?:\.\d{1,3}){3}|::|\[::\]):(\d+)")

def classify(addr):
    if addr.startswith("127."):
        return "loopback only"
    if addr in ("0.0.0.0", "::", "[::]"):
        return "ALL INTERFACES - justify or restrict"
    return "specific address - confirm who can reach it"

def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("capture", help="text file with saved socket-listing output")
    args = ap.parse_args()
    seen = set()
    with open(args.capture, encoding="utf-8", errors="replace") as f:
        for line in f:
            for addr, port in ADDR.findall(line):
                if (addr, port) in seen:
                    continue
                seen.add((addr, port))
                print(f"{addr}:{port}  {classify(addr)}")
    print(f"{len(seen)} listening address(es) reviewed.")
    return 0

if __name__ == "__main__":
    sys.exit(main())
