#!/usr/bin/env python3
# canvas_paint_coverage_art.py
# Source: original (written for this reference collection; not collected from an external project)
# Author: ai-agents-complete-reference contributors
# Licence: MIT
# Source URL: none (original work)
# Usage: python3 canvas_paint_coverage_art.py --help
# Safety: local only; no network, no deletion, no external commands, no secrets;
#         writes only to an explicit --output path, otherwise prints to stdout.
"""Estimate paint volume for a canvas with multiple coats.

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
    area=a.width_cm*a.height_cm/10000; litres=area*a.coats/max(a.coverage_m2_per_litre,1e-9)
    return f"canvas area={area:.3f} m2; paint approx {litres*1000:.1f} mL for {a.coats} coats"

def main():
    p = argparse.ArgumentParser(description='Estimate paint volume for a canvas with multiple coats.')
    p.add_argument("--width-cm", type=float, default=80, help='Canvas width cm')
    p.add_argument("--height-cm", type=float, default=60, help='Canvas height cm')
    p.add_argument("--coats", type=int, default=2, help='Number of coats')
    p.add_argument("--coverage-m2-per-litre", type=float, default=8, help='Coverage m2 per litre')
    p.add_argument("-o", "--output", help="Write result to this path instead of stdout")
    a = p.parse_args()
    emit(a, run(a))

if __name__ == "__main__":
    main()
