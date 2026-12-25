#!/usr/bin/env python3
# gravitational_force_newton.py
# Source: original (written for this reference collection; not collected from an external project)
# Author: ai-agents-complete-reference contributors
# Licence: MIT
# Source URL: none (original work)
# Usage: python3 gravitational_force_newton.py --help
# Safety: local only; no network, no deletion, no external commands, no secrets;
#         writes only to an explicit --output path, otherwise prints to stdout.
"""Compute Newtonian gravitational force between two masses.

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
    f=6.67430e-11*a.mass1_kg*a.mass2_kg/max(a.distance_m**2,1e-18)
    return f"gravitational force={f:.4e} N"

def main():
    p = argparse.ArgumentParser(description='Compute Newtonian gravitational force between two masses.')
    p.add_argument("--mass1-kg", type=float, default=70, help='First mass kg')
    p.add_argument("--mass2-kg", type=float, default=70, help='Second mass kg')
    p.add_argument("--distance-m", type=float, default=1, help='Separation metres')
    p.add_argument("-o", "--output", help="Write result to this path instead of stdout")
    a = p.parse_args()
    emit(a, run(a))

if __name__ == "__main__":
    main()
