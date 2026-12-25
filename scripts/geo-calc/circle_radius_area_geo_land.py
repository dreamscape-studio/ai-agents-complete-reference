#!/usr/bin/env python3
# circle_radius_area_geo_land.py
# Source: original (written for this reference collection; not collected from an external project)
# Author: ai-agents-complete-reference contributors
# Licence: MIT
# Source URL: none (original work)
# Usage: python3 circle_radius_area_geo_land.py --help
# Safety: local only; no network, no deletion, no external commands, no secrets;
#         writes only to an explicit --output path, otherwise prints to stdout.
"""Area and circumference of a circular land parcel.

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
    area=math.pi*a.radius_m**2; circ=2*math.pi*a.radius_m
    return f"area={area:.2f} m2 ({area/10000:.4f} ha); circumference={circ:.2f} m"

def main():
    p = argparse.ArgumentParser(description='Area and circumference of a circular land parcel.')
    p.add_argument("--radius-m", type=float, default=100, help='Radius metres')
    p.add_argument("-o", "--output", help="Write result to this path instead of stdout")
    a = p.parse_args()
    emit(a, run(a))

if __name__ == "__main__":
    main()
