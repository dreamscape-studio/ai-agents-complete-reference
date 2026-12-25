#!/usr/bin/env python3
# mac_address_validate.py
# Source: original (written for this reference collection; not collected from an external project)
# Author: ai-agents-complete-reference contributors
# Licence: MIT
# Source URL: none (original work)
# Usage: python3 mac_address_validate.py --help
# Safety: local only; no network, no deletion, no external commands, no secrets;
#         writes only to an explicit --output path, otherwise prints to stdout.
"""Validate and normalise a MAC address string (offline).

Safety: reads local input only, makes no network calls, runs no external
commands, asks for no secrets, and writes only when --output is given.
"""
import argparse, sys
from pathlib import Path
import re

def emit(args, out):
    if not out.endswith("\n"):
        out += "\n"
    if getattr(args, "output", None):
        Path(args.output).write_text(out, encoding="utf-8")
    else:
        sys.stdout.write(out)

def run(a):
    s = a.address.strip()
    digits = re.sub(r"[:.\-]", "", s)
    if not re.fullmatch(r"[0-9a-fA-F]{12}", digits):
        raise SystemExit("error: not a valid MAC address: %r" % s)
    pairs = [digits[i:i+2].lower() for i in range(0, 12, 2)]
    first = int(pairs[0], 16)
    kind = "multicast" if first & 1 else "unicast"
    admin = "locally administered" if first & 2 else "globally administered (OUI)"
    return "normalised: %s\ntype: %s, %s" % (":".join(pairs), kind, admin)

def main():
    p = argparse.ArgumentParser(description='Validate and normalise a MAC address string (offline).')
    p.add_argument("address", help="MAC address, e.g. aa:bb:cc:dd:ee:ff")
    p.add_argument("-o", "--output", help="Write result to this path instead of stdout")
    a = p.parse_args()
    emit(a, run(a))

if __name__ == "__main__":
    main()
