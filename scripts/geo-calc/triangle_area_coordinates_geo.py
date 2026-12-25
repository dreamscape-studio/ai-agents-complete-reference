#!/usr/bin/env python3
# triangle_area_coordinates_geo.py
# Source: original (written for this reference collection; not collected from an external project)
# Author: ai-agents-complete-reference contributors
# Licence: MIT
# Source URL: none (original work)
# Usage: python3 triangle_area_coordinates_geo.py --help
# Safety: local only; no network, no deletion, no external commands, no secrets;
#         writes only to an explicit --output path, otherwise prints to stdout.
"""Triangle area from three coordinate pairs.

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
    area=abs(a.x1*(a.y2-a.y3)+a.x2*(a.y3-a.y1)+a.x3*(a.y1-a.y2))/2
    return f"triangle area={area:.3f} square units"

def main():
    p = argparse.ArgumentParser(description='Triangle area from three coordinate pairs.')
    p.add_argument("--x1", type=float, default=0, help='x1')
    p.add_argument("--y1", type=float, default=0, help='y1')
    p.add_argument("--x2", type=float, default=10, help='x2')
    p.add_argument("--y2", type=float, default=0, help='y2')
    p.add_argument("--x3", type=float, default=0, help='x3')
    p.add_argument("--y3", type=float, default=5, help='y3')
    p.add_argument("-o", "--output", help="Write result to this path instead of stdout")
    a = p.parse_args()
    emit(a, run(a))

if __name__ == "__main__":
    main()
