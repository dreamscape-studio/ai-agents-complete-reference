#!/usr/bin/env python3
# coordinate_precision_grid.py
# Source: original (written for this reference collection; not collected from an external project)
# Author: ai-agents-complete-reference contributors
# Licence: MIT
# Source URL: none (original work)
# Usage: python3 coordinate_precision_grid.py --help
# Safety: local only; no network, no deletion, no external commands, no secrets;
#         writes only to an explicit --output path, otherwise prints to stdout.
"""Ground size of one unit in the last decimal place of coordinates.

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
    step=10**(-a.decimal_places); lat_m=step*111320; lon_m=step*111320*math.cos(math.radians(a.latitude))
    return f"{a.decimal_places} dp: 1 unit approx {lat_m:.3f} m latitude, {lon_m:.3f} m longitude at lat {a.latitude:g}"

def main():
    p = argparse.ArgumentParser(description='Ground size of one unit in the last decimal place of coordinates.')
    p.add_argument("--decimal-places", type=int, default=5, help='Decimal places in lat/lon')
    p.add_argument("--latitude", type=float, default=30, help='Latitude for longitude scaling')
    p.add_argument("-o", "--output", help="Write result to this path instead of stdout")
    a = p.parse_args()
    emit(a, run(a))

if __name__ == "__main__":
    main()
