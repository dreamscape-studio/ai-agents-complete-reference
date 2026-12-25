#!/usr/bin/env python3
# bounding_box_coordinates.py
# Source: original (written for this reference collection; not collected from an external project)
# Author: ai-agents-complete-reference contributors
# Licence: MIT
# Source URL: none (original work)
# Usage: python3 bounding_box_coordinates.py --help
# Safety: local only; no network, no deletion, no external commands, no secrets;
#         writes only to an explicit --output path, otherwise prints to stdout.
"""Bounding box around a point for a given radius.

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
    dlat=a.radius_km/111.32; dlon=a.radius_km/max(111.32*math.cos(math.radians(a.lat)),1e-9)
    return f"lat {a.lat-dlat:.6f}..{a.lat+dlat:.6f}; lon {a.lon-dlon:.6f}..{a.lon+dlon:.6f}"

def main():
    p = argparse.ArgumentParser(description='Bounding box around a point for a given radius.')
    p.add_argument("--lat", type=float, default=30.0444, help='Centre latitude')
    p.add_argument("--lon", type=float, default=31.2357, help='Centre longitude')
    p.add_argument("--radius-km", type=float, default=10, help='Radius km')
    p.add_argument("-o", "--output", help="Write result to this path instead of stdout")
    a = p.parse_args()
    emit(a, run(a))

if __name__ == "__main__":
    main()
