#!/usr/bin/env python3
# body_mass_index_sport.py
# Source: original (written for this reference collection; not collected from an external project)
# Author: ai-agents-complete-reference contributors
# Licence: MIT
# Source URL: none (original work)
# Usage: python3 body_mass_index_sport.py --help
# Safety: local only; no network, no deletion, no external commands, no secrets;
#         writes only to an explicit --output path, otherwise prints to stdout.
"""Compute BMI and healthy weight range for an athlete.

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
    h=max(a.height_m,1e-9); bmi=a.weight_kg/(h*h)
    return f"BMI={bmi:.2f}; healthy range for height: {18.5*h*h:.1f}-{24.9*h*h:.1f} kg"

def main():
    p = argparse.ArgumentParser(description='Compute BMI and healthy weight range for an athlete.')
    p.add_argument("--weight-kg", type=float, default=75, help='Weight kg')
    p.add_argument("--height-m", type=float, default=1.78, help='Height metres')
    p.add_argument("-o", "--output", help="Write result to this path instead of stdout")
    a = p.parse_args()
    emit(a, run(a))

if __name__ == "__main__":
    main()
