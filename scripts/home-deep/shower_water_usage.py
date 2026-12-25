#!/usr/bin/env python3
# shower_water_usage.py
# Source: original (written for this reference collection; not collected from an external project)
# Author: ai-agents-complete-reference contributors
# Licence: MIT
# Source URL: none (original work)
# Usage: python3 shower_water_usage.py --help
# Safety: local only; no network, no deletion, no external commands, no secrets;
#         writes only to an explicit --output path, otherwise prints to stdout.
"""Estimate shower water use and heating energy.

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
    litres=a.flow_litres_per_min*a.minutes; kwh=litres*4186*a.delta_c/3600000
    return f"water={litres:.1f} L; heating energy approx {kwh:.3f} kWh"

def main():
    p = argparse.ArgumentParser(description='Estimate shower water use and heating energy.')
    p.add_argument("--flow-litres-per-min", type=float, default=9, help='Shower flow L/min')
    p.add_argument("--minutes", type=float, default=8, help='Shower minutes')
    p.add_argument("--delta-c", type=float, default=25, help='Heating rise C')
    p.add_argument("-o", "--output", help="Write result to this path instead of stdout")
    a = p.parse_args()
    emit(a, run(a))

if __name__ == "__main__":
    main()
