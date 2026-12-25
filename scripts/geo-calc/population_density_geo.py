#!/usr/bin/env python3
# population_density_geo.py
# Source: original (written for this reference collection; not collected from an external project)
# Author: ai-agents-complete-reference contributors
# Licence: MIT
# Source URL: none (original work)
# Usage: python3 population_density_geo.py --help
# Safety: local only; no network, no deletion, no external commands, no secrets;
#         writes only to an explicit --output path, otherwise prints to stdout.
"""Compute population density and land per person.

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
    density=a.population/max(a.area_km2,1e-9)
    return f"density={density:.2f} people/km2; land per person={a.area_km2*1e6/max(a.population,1):.1f} m2"

def main():
    p = argparse.ArgumentParser(description='Compute population density and land per person.')
    p.add_argument("--population", type=int, default=1000000, help='Population')
    p.add_argument("--area-km2", type=float, default=250, help='Area km2')
    p.add_argument("-o", "--output", help="Write result to this path instead of stdout")
    a = p.parse_args()
    emit(a, run(a))

if __name__ == "__main__":
    main()
