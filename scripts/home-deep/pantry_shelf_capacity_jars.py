#!/usr/bin/env python3
# pantry_shelf_capacity_jars.py
# Source: original (written for this reference collection; not collected from an external project)
# Author: ai-agents-complete-reference contributors
# Licence: MIT
# Source URL: none (original work)
# Usage: python3 pantry_shelf_capacity_jars.py --help
# Safety: local only; no network, no deletion, no external commands, no secrets;
#         writes only to an explicit --output path, otherwise prints to stdout.
"""Estimate how many jars fit on pantry shelves.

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
    per_row=int(a.shelf_length_cm//max(a.jar_diameter_cm,1e-9)); rows=int(a.shelf_depth_cm//max(a.jar_diameter_cm,1e-9))
    return f"jars approx {per_row*rows*a.shelves} ({per_row} across x {rows} deep x {a.shelves} shelves)"

def main():
    p = argparse.ArgumentParser(description='Estimate how many jars fit on pantry shelves.')
    p.add_argument("--shelf-length-cm", type=float, default=120, help='Shelf length cm')
    p.add_argument("--shelves", type=int, default=4, help='Number of shelves')
    p.add_argument("--jar-diameter-cm", type=float, default=9, help='Jar diameter cm')
    p.add_argument("--shelf-depth-cm", type=float, default=35, help='Shelf depth cm')
    p.add_argument("-o", "--output", help="Write result to this path instead of stdout")
    a = p.parse_args()
    emit(a, run(a))

if __name__ == "__main__":
    main()
