#!/usr/bin/env python3
# watershed_area_runoff_geo.py
# Source: original (written for this reference collection; not collected from an external project)
# Author: ai-agents-complete-reference contributors
# Licence: MIT
# Source URL: none (original work)
# Usage: python3 watershed_area_runoff_geo.py --help
# Safety: local only; no network, no deletion, no external commands, no secrets;
#         writes only to an explicit --output path, otherwise prints to stdout.
"""Estimate runoff volume from rainfall over a catchment.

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
    vol=a.area_km2*1e6*(a.rainfall_mm/1000)*a.runoff_coefficient
    return f"runoff volume approx {vol:.0f} m3 ({vol/1e6:.3f} million m3)"

def main():
    p = argparse.ArgumentParser(description='Estimate runoff volume from rainfall over a catchment.')
    p.add_argument("--area-km2", type=float, default=50, help='Catchment area km2')
    p.add_argument("--rainfall-mm", type=float, default=40, help='Rainfall mm')
    p.add_argument("--runoff-coefficient", type=float, default=0.35, help='Runoff coefficient 0-1')
    p.add_argument("-o", "--output", help="Write result to this path instead of stdout")
    a = p.parse_args()
    emit(a, run(a))

if __name__ == "__main__":
    main()
