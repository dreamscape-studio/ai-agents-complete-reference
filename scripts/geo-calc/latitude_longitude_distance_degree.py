#!/usr/bin/env python3
# latitude_longitude_distance_degree.py
# Source: original (written for this reference collection; not collected from an external project)
# Author: ai-agents-complete-reference contributors
# Licence: MIT
# Source URL: none (original work)
# Usage: python3 latitude_longitude_distance_degree.py --help
# Safety: local only; no network, no deletion, no external commands, no secrets;
#         writes only to an explicit --output path, otherwise prints to stdout.
"""Ground length of one degree of latitude/longitude.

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
    lat_km=111.13292-0.55982*math.cos(2*math.radians(a.latitude))
    lon_km=111.41284*math.cos(math.radians(a.latitude))-0.0935*math.cos(3*math.radians(a.latitude))
    return f"at lat {a.latitude:g}: 1 deg latitude approx {lat_km:.3f} km; 1 deg longitude approx {lon_km:.3f} km"

def main():
    p = argparse.ArgumentParser(description='Ground length of one degree of latitude/longitude.')
    p.add_argument("--latitude", type=float, default=30, help='Latitude degrees')
    p.add_argument("-o", "--output", help="Write result to this path instead of stdout")
    a = p.parse_args()
    emit(a, run(a))

if __name__ == "__main__":
    main()
