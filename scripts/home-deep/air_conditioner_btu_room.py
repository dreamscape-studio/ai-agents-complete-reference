#!/usr/bin/env python3
# air_conditioner_btu_room.py
# Source: original (written for this reference collection; not collected from an external project)
# Author: ai-agents-complete-reference contributors
# Licence: MIT
# Source URL: none (original work)
# Usage: python3 air_conditioner_btu_room.py --help
# Safety: local only; no network, no deletion, no external commands, no secrets;
#         writes only to an explicit --output path, otherwise prints to stdout.
"""Estimate air-conditioner size (BTU/h) for a room.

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
    btu=a.area_m2*600*a.sun_factor*(a.ceiling_m/2.7)
    return f"approx {btu:.0f} BTU/h = {btu*0.000293:.2f} kW cooling (rule of thumb)"

def main():
    p = argparse.ArgumentParser(description='Estimate air-conditioner size (BTU/h) for a room.')
    p.add_argument("--area-m2", type=float, default=20, help='Room area m2')
    p.add_argument("--ceiling-m", type=float, default=2.7, help='Ceiling height m')
    p.add_argument("--sun-factor", type=float, default=1.1, help='Sun/exposure factor')
    p.add_argument("-o", "--output", help="Write result to this path instead of stdout")
    a = p.parse_args()
    emit(a, run(a))

if __name__ == "__main__":
    main()
