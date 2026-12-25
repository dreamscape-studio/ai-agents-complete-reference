#!/usr/bin/env python3
# break_even_price_office.py
# Source: original (written for this reference collection; not collected from an external project)
# Author: ai-agents-complete-reference contributors
# Licence: MIT
# Source URL: none (original work)
# Usage: python3 break_even_price_office.py --help
# Safety: local only; no network, no deletion, no external commands, no secrets;
#         writes only to an explicit --output path, otherwise prints to stdout.
"""Compute break-even price given fixed and variable costs.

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
    price=a.variable_cost_per_unit+a.fixed_costs/max(a.expected_units,1)
    return f"break-even price at {a.expected_units} units={price:.2f} per unit"

def main():
    p = argparse.ArgumentParser(description='Compute break-even price given fixed and variable costs.')
    p.add_argument("--fixed-costs", type=float, default=30000, help='Fixed costs')
    p.add_argument("--variable-cost-per-unit", type=float, default=12, help='Variable cost per unit')
    p.add_argument("--expected-units", type=int, default=2000, help='Expected units')
    p.add_argument("-o", "--output", help="Write result to this path instead of stdout")
    a = p.parse_args()
    emit(a, run(a))

if __name__ == "__main__":
    main()
