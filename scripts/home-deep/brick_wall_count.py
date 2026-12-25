#!/usr/bin/env python3
# brick_wall_count.py
# Source: original (written for this reference collection; not collected from an external project)
# Author: ai-agents-complete-reference contributors
# Licence: MIT
# Source URL: none (original work)
# Usage: python3 brick_wall_count.py --help
# Safety: local only; no network, no deletion, no external commands, no secrets;
#         writes only to an explicit --output path, otherwise prints to stdout.
"""Estimate bricks and mortar for a wall.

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
    area=a.length_m*a.height_m; bricks=math.ceil(area*a.bricks_per_m2*(1+a.waste_percent/100))
    return f"wall area={area:.2f} m2; bricks approx {bricks}"

def main():
    p = argparse.ArgumentParser(description='Estimate bricks and mortar for a wall.')
    p.add_argument("--length-m", type=float, default=5, help='Wall length m')
    p.add_argument("--height-m", type=float, default=2, help='Wall height m')
    p.add_argument("--bricks-per-m2", type=float, default=60, help='Bricks per m2')
    p.add_argument("--waste-percent", type=float, default=5, help='Waste percent')
    p.add_argument("-o", "--output", help="Write result to this path instead of stdout")
    a = p.parse_args()
    emit(a, run(a))

if __name__ == "__main__":
    main()
