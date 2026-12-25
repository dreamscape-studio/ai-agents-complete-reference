#!/usr/bin/env python3
# contour_interval_elevation.py
# Source: original (written for this reference collection; not collected from an external project)
# Author: ai-agents-complete-reference contributors
# Licence: MIT
# Source URL: none (original work)
# Usage: python3 contour_interval_elevation.py --help
# Safety: local only; no network, no deletion, no external commands, no secrets;
#         writes only to an explicit --output path, otherwise prints to stdout.
"""Count contour lines crossed between two elevations.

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
    lines=abs(a.elevation_high_m-a.elevation_low_m)/max(a.interval_m,1e-9)
    return f"elevation change={abs(a.elevation_high_m-a.elevation_low_m):g} m; contour intervals crossed={lines:.2f}"

def main():
    p = argparse.ArgumentParser(description='Count contour lines crossed between two elevations.')
    p.add_argument("--elevation-low-m", type=float, default=200, help='Low elevation m')
    p.add_argument("--elevation-high-m", type=float, default=650, help='High elevation m')
    p.add_argument("--interval-m", type=float, default=25, help='Contour interval m')
    p.add_argument("-o", "--output", help="Write result to this path instead of stdout")
    a = p.parse_args()
    emit(a, run(a))

if __name__ == "__main__":
    main()
