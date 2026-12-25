#!/usr/bin/env python3
# gutter_rainfall_runoff.py
# Source: original (written for this reference collection; not collected from an external project)
# Author: ai-agents-complete-reference contributors
# Licence: MIT
# Source URL: none (original work)
# Usage: python3 gutter_rainfall_runoff.py --help
# Safety: local only; no network, no deletion, no external commands, no secrets;
#         writes only to an explicit --output path, otherwise prints to stdout.
"""Estimate peak roof runoff flow for gutter sizing.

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
    litres_per_sec=a.roof_area_m2*a.rain_intensity_mm_h/3600
    return f"peak runoff approx {litres_per_sec:.3f} L/s ({litres_per_sec*60:.1f} L/min)"

def main():
    p = argparse.ArgumentParser(description='Estimate peak roof runoff flow for gutter sizing.')
    p.add_argument("--roof-area-m2", type=float, default=100, help='Roof area m2')
    p.add_argument("--rain-intensity-mm-h", type=float, default=50, help='Rain intensity mm/h')
    p.add_argument("-o", "--output", help="Write result to this path instead of stdout")
    a = p.parse_args()
    emit(a, run(a))

if __name__ == "__main__":
    main()
