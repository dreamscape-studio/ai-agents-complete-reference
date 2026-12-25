#!/usr/bin/env python3
# washing_machine_water_energy.py
# Source: original (written for this reference collection; not collected from an external project)
# Author: ai-agents-complete-reference contributors
# Licence: MIT
# Source URL: none (original work)
# Usage: python3 washing_machine_water_energy.py --help
# Safety: local only; no network, no deletion, no external commands, no secrets;
#         writes only to an explicit --output path, otherwise prints to stdout.
"""Estimate washing machine water and energy per month.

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
    loads=a.loads_per_week*52/12
    return f"per month approx {loads:.1f} loads: {loads*a.litres_per_load:.0f} L water, {loads*a.kwh_per_load:.2f} kWh"

def main():
    p = argparse.ArgumentParser(description='Estimate washing machine water and energy per month.')
    p.add_argument("--litres-per-load", type=float, default=50, help='Litres per load')
    p.add_argument("--kwh-per-load", type=float, default=0.8, help='kWh per load')
    p.add_argument("--loads-per-week", type=float, default=5, help='Loads per week')
    p.add_argument("-o", "--output", help="Write result to this path instead of stdout")
    a = p.parse_args()
    emit(a, run(a))

if __name__ == "__main__":
    main()
