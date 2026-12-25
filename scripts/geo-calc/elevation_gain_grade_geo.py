#!/usr/bin/env python3
# elevation_gain_grade_geo.py
# Source: original (written for this reference collection; not collected from an external project)
# Author: ai-agents-complete-reference contributors
# Licence: MIT
# Source URL: none (original work)
# Usage: python3 elevation_gain_grade_geo.py --help
# Safety: local only; no network, no deletion, no external commands, no secrets;
#         writes only to an explicit --output path, otherwise prints to stdout.
"""Compute average grade from elevation gain and distance.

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
    grade=100*a.gain_m/max(a.distance_km*1000,1e-9)
    return f"average grade={grade:.2f}% ({math.degrees(math.atan(grade/100)):.2f} degrees)"

def main():
    p = argparse.ArgumentParser(description='Compute average grade from elevation gain and distance.')
    p.add_argument("--gain-m", type=float, default=500, help='Elevation gain m')
    p.add_argument("--distance-km", type=float, default=10, help='Distance km')
    p.add_argument("-o", "--output", help="Write result to this path instead of stdout")
    a = p.parse_args()
    emit(a, run(a))

if __name__ == "__main__":
    main()
