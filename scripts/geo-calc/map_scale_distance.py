#!/usr/bin/env python3
# map_scale_distance.py
# Source: original (written for this reference collection; not collected from an external project)
# Author: ai-agents-complete-reference contributors
# Licence: MIT
# Source URL: none (original work)
# Usage: python3 map_scale_distance.py --help
# Safety: local only; no network, no deletion, no external commands, no secrets;
#         writes only to an explicit --output path, otherwise prints to stdout.
"""Convert map distance to ground distance by scale.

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
    ground_m=a.map_cm/100*a.scale_denominator
    return f"ground distance={ground_m:.1f} m ({ground_m/1000:.3f} km) at 1:{a.scale_denominator:g}"

def main():
    p = argparse.ArgumentParser(description='Convert map distance to ground distance by scale.')
    p.add_argument("--map-cm", type=float, default=5, help='Distance on map cm')
    p.add_argument("--scale-denominator", type=float, default=50000, help='Scale denominator (1:50000)')
    p.add_argument("-o", "--output", help="Write result to this path instead of stdout")
    a = p.parse_args()
    emit(a, run(a))

if __name__ == "__main__":
    main()
