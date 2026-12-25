#!/usr/bin/env python3
# oven_preheat_energy.py
# Source: original (written for this reference collection; not collected from an external project)
# Author: ai-agents-complete-reference contributors
# Licence: MIT
# Source URL: none (original work)
# Usage: python3 oven_preheat_energy.py --help
# Safety: local only; no network, no deletion, no external commands, no secrets;
#         writes only to an explicit --output path, otherwise prints to stdout.
"""Estimate oven energy for preheat plus cooking.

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
    kwh=a.power_kw*((a.preheat_min+a.cook_min*a.duty_cycle)/60)
    return f"energy approx {kwh:.3f} kWh"

def main():
    p = argparse.ArgumentParser(description='Estimate oven energy for preheat plus cooking.')
    p.add_argument("--power-kw", type=float, default=2.2, help='Oven power kW')
    p.add_argument("--preheat-min", type=float, default=15, help='Preheat minutes')
    p.add_argument("--cook-min", type=float, default=45, help='Cooking minutes')
    p.add_argument("--duty-cycle", type=float, default=0.6, help='Average duty cycle 0-1')
    p.add_argument("-o", "--output", help="Write result to this path instead of stdout")
    a = p.parse_args()
    emit(a, run(a))

if __name__ == "__main__":
    main()
