#!/usr/bin/env python3
# rainfall_volume_catchment.py
# Source: original (written for this reference collection; not collected from an external project)
# Author: ai-agents-complete-reference contributors
# Licence: MIT
# Source URL: none (original work)
# Usage: python3 rainfall_volume_catchment.py --help
# Safety: local only; no network, no deletion, no external commands, no secrets;
#         writes only to an explicit --output path, otherwise prints to stdout.
"""Rainfall volume over an area in litres and cubic metres.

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
    litres=a.area_m2*a.rainfall_mm
    return f"rainfall volume={litres:.0f} L = {litres/1000:.3f} m3"

def main():
    p = argparse.ArgumentParser(description='Rainfall volume over an area in litres and cubic metres.')
    p.add_argument("--area-m2", type=float, default=500, help='Area m2')
    p.add_argument("--rainfall-mm", type=float, default=20, help='Rainfall mm')
    p.add_argument("-o", "--output", help="Write result to this path instead of stdout")
    a = p.parse_args()
    emit(a, run(a))

if __name__ == "__main__":
    main()
