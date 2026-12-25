#!/usr/bin/env python3
# bathroom_tile_area_walls.py
# Source: original (written for this reference collection; not collected from an external project)
# Author: ai-agents-complete-reference contributors
# Licence: MIT
# Source URL: none (original work)
# Usage: python3 bathroom_tile_area_walls.py --help
# Safety: local only; no network, no deletion, no external commands, no secrets;
#         writes only to an explicit --output path, otherwise prints to stdout.
"""Compute bathroom wall tile area minus openings.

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
    area=max(a.perimeter_m*a.tile_height_m-a.openings_m2,0)
    return f"net tile area={area:.2f} m2 (add waste before ordering)"

def main():
    p = argparse.ArgumentParser(description='Compute bathroom wall tile area minus openings.')
    p.add_argument("--perimeter-m", type=float, default=9, help='Room perimeter m')
    p.add_argument("--tile-height-m", type=float, default=2.2, help='Tile height m')
    p.add_argument("--openings-m2", type=float, default=2, help='Door/window openings m2')
    p.add_argument("-o", "--output", help="Write result to this path instead of stdout")
    a = p.parse_args()
    emit(a, run(a))

if __name__ == "__main__":
    main()
