#!/usr/bin/env python3
# true_north_bearing_convert.py
# Source: original (written for this reference collection; not collected from an external project)
# Author: ai-agents-complete-reference contributors
# Licence: MIT
# Source URL: none (original work)
# Usage: python3 true_north_bearing_convert.py --help
# Safety: local only; no network, no deletion, no external commands, no secrets;
#         writes only to an explicit --output path, otherwise prints to stdout.
"""Convert true bearing to magnetic bearing using declination.

Safety: reads local input only, makes no network calls, runs no external
commands, asks for no secrets, and writes only when --output is given.
All arguments have demo defaults, so running with no arguments works.
"""
import argparse, math, sys
from pathlib import Path


def emit(args, out):
    if not out.endswith("\n"):
        out += "\n"
    if getattr(args, "output", None):
        Path(args.output).write_text(out, encoding="utf-8")
    else:
        sys.stdout.write(out)

def run(a):
    mag=(a.true_bearing-a.declination_deg)%360
    return f"magnetic bearing={mag:.2f} degrees"

def main():
    p = argparse.ArgumentParser(description='Convert true bearing to magnetic bearing using declination.')
    p.add_argument("--true-bearing", type=float, default=49, help='True bearing degrees')
    p.add_argument("--declination-deg", type=float, default=4, help='Declination degrees (east positive)')
    p.add_argument("-o", "--output", help="Write result to this path instead of stdout")
    a = p.parse_args()
    emit(a, run(a))

if __name__ == "__main__":
    main()
