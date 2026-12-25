#!/usr/bin/env python3
# kitchen_countertop_area_cost.py
# Source: original (written for this reference collection; not collected from an external project)
# Author: ai-agents-complete-reference contributors
# Licence: MIT
# Source URL: none (original work)
# Usage: python3 kitchen_countertop_area_cost.py --help
# Safety: local only; no network, no deletion, no external commands, no secrets;
#         writes only to an explicit --output path, otherwise prints to stdout.
"""Estimate countertop area and cost from runs.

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
    area=a.run_length_m*a.depth_cm/100
    return f"countertop area={area:.3f} m2; material approx {area*a.price_per_m2:.2f}"

def main():
    p = argparse.ArgumentParser(description='Estimate countertop area and cost from runs.')
    p.add_argument("--run-length-m", type=float, default=6, help='Total run length m')
    p.add_argument("--depth-cm", type=float, default=65, help='Depth cm')
    p.add_argument("--price-per-m2", type=float, default=300, help='Price per m2')
    p.add_argument("-o", "--output", help="Write result to this path instead of stdout")
    a = p.parse_args()
    emit(a, run(a))

if __name__ == "__main__":
    main()
