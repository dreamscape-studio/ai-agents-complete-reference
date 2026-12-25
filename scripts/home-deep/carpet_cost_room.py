#!/usr/bin/env python3
# carpet_cost_room.py
# Source: original (written for this reference collection; not collected from an external project)
# Author: ai-agents-complete-reference contributors
# Licence: MIT
# Source URL: none (original work)
# Usage: python3 carpet_cost_room.py --help
# Safety: local only; no network, no deletion, no external commands, no secrets;
#         writes only to an explicit --output path, otherwise prints to stdout.
"""Estimate carpet cost including underlay and fitting.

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
    area=a.length_m*a.width_m; total=area*(a.price_per_m2+a.underlay_per_m2)+a.fitting_fee
    return f"area={area:.2f} m2; total approx {total:.2f}"

def main():
    p = argparse.ArgumentParser(description='Estimate carpet cost including underlay and fitting.')
    p.add_argument("--length-m", type=float, default=5, help='Length m')
    p.add_argument("--width-m", type=float, default=4, help='Width m')
    p.add_argument("--price-per-m2", type=float, default=35, help='Carpet price per m2')
    p.add_argument("--underlay-per-m2", type=float, default=8, help='Underlay per m2')
    p.add_argument("--fitting-fee", type=float, default=120, help='Fitting fee')
    p.add_argument("-o", "--output", help="Write result to this path instead of stdout")
    a = p.parse_args()
    emit(a, run(a))

if __name__ == "__main__":
    main()
