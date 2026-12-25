#!/usr/bin/env python3
# wallpaper_rolls_needed.py
# Source: original (written for this reference collection; not collected from an external project)
# Author: ai-agents-complete-reference contributors
# Licence: MIT
# Source URL: none (original work)
# Usage: python3 wallpaper_rolls_needed.py --help
# Safety: local only; no network, no deletion, no external commands, no secrets;
#         writes only to an explicit --output path, otherwise prints to stdout.
"""Estimate wallpaper rolls for a room's walls.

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
    area=a.perimeter_m*a.height_m*(1+a.waste_percent/100); rolls=math.ceil(area/max(a.roll_coverage_m2,1e-9))
    return f"wall area with waste={area:.2f} m2; rolls needed={rolls}"

def main():
    p = argparse.ArgumentParser(description="Estimate wallpaper rolls for a room's walls.")
    p.add_argument("--perimeter-m", type=float, default=14, help='Room perimeter m')
    p.add_argument("--height-m", type=float, default=2.5, help='Wall height m')
    p.add_argument("--roll-coverage-m2", type=float, default=5, help='Coverage per roll m2')
    p.add_argument("--waste-percent", type=float, default=10, help='Waste percent')
    p.add_argument("-o", "--output", help="Write result to this path instead of stdout")
    a = p.parse_args()
    emit(a, run(a))

if __name__ == "__main__":
    main()
