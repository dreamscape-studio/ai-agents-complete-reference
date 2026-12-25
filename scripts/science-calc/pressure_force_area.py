#!/usr/bin/env python3
# pressure_force_area.py
# Source: original (written for this reference collection; not collected from an external project)
# Author: ai-agents-complete-reference contributors
# Licence: MIT
# Source URL: none (original work)
# Usage: python3 pressure_force_area.py --help
# Safety: local only; no network, no deletion, no external commands, no secrets;
#         writes only to an explicit --output path, otherwise prints to stdout.
"""Compute pressure from force and area in pascals and bar.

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
    p=a.force_n/max(a.area_m2,1e-12)
    return f"pressure={p:.4f} Pa = {p/100000:.6f} bar = {p/101325:.6f} atm"

def main():
    p = argparse.ArgumentParser(description='Compute pressure from force and area in pascals and bar.')
    p.add_argument("--force-n", type=float, default=1000, help='Force in newtons')
    p.add_argument("--area-m2", type=float, default=0.5, help='Area in m^2')
    p.add_argument("-o", "--output", help="Write result to this path instead of stdout")
    a = p.parse_args()
    emit(a, run(a))

if __name__ == "__main__":
    main()
