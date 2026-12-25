#!/usr/bin/env python3
# antipode_coordinates.py
# Source: original (written for this reference collection; not collected from an external project)
# Author: ai-agents-complete-reference contributors
# Licence: MIT
# Source URL: none (original work)
# Usage: python3 antipode_coordinates.py --help
# Safety: local only; no network, no deletion, no external commands, no secrets;
#         writes only to an explicit --output path, otherwise prints to stdout.
"""Find the antipode (opposite side of Earth) of a point.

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
    alat=-a.lat; alon=((a.lon+180+540)%360)-180
    return f"antipode lat={alat:.6f}, lon={alon:.6f}"

def main():
    p = argparse.ArgumentParser(description='Find the antipode (opposite side of Earth) of a point.')
    p.add_argument("--lat", type=float, default=30.0444, help='Latitude')
    p.add_argument("--lon", type=float, default=31.2357, help='Longitude')
    p.add_argument("-o", "--output", help="Write result to this path instead of stdout")
    a = p.parse_args()
    emit(a, run(a))

if __name__ == "__main__":
    main()
