#!/usr/bin/env python3
# tile_grout_quantity.py
# Source: original (written for this reference collection; not collected from an external project)
# Author: ai-agents-complete-reference contributors
# Licence: MIT
# Source URL: none (original work)
# Usage: python3 tile_grout_quantity.py --help
# Safety: local only; no network, no deletion, no external commands, no secrets;
#         writes only to an explicit --output path, otherwise prints to stdout.
"""Estimate grout needed for a tiled area.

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
    tile_m=a.tile_cm/100; joint_m=a.joint_mm/1000
    frac=1-(tile_m/(tile_m+joint_m))**2; vol=a.area_m2*frac*(a.depth_mm/1000)
    return f"grout volume approx {vol*1000:.2f} L; at 1.6 kg/L approx {vol*1600:.2f} kg"

def main():
    p = argparse.ArgumentParser(description='Estimate grout needed for a tiled area.')
    p.add_argument("--area-m2", type=float, default=10, help='Tiled area m2')
    p.add_argument("--tile-cm", type=float, default=30, help='Square tile side cm')
    p.add_argument("--joint-mm", type=float, default=3, help='Joint width mm')
    p.add_argument("--depth-mm", type=float, default=8, help='Tile thickness mm')
    p.add_argument("-o", "--output", help="Write result to this path instead of stdout")
    a = p.parse_args()
    emit(a, run(a))

if __name__ == "__main__":
    main()
