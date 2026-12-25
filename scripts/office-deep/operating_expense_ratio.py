#!/usr/bin/env python3
# operating_expense_ratio.py
# Source: original (written for this reference collection; not collected from an external project)
# Author: ai-agents-complete-reference contributors
# Licence: MIT
# Source URL: none (original work)
# Usage: python3 operating_expense_ratio.py --help
# Safety: local only; no network, no deletion, no external commands, no secrets;
#         writes only to an explicit --output path, otherwise prints to stdout.
"""Compute operating expense ratio.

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
    ratio=100*a.operating_expenses/max(a.revenue,1e-9)
    return f"operating expense ratio={ratio:.2f}% of revenue"

def main():
    p = argparse.ArgumentParser(description='Compute operating expense ratio.')
    p.add_argument("--operating-expenses", type=float, default=80000, help='Operating expenses')
    p.add_argument("--revenue", type=float, default=250000, help='Revenue')
    p.add_argument("-o", "--output", help="Write result to this path instead of stdout")
    a = p.parse_args()
    emit(a, run(a))

if __name__ == "__main__":
    main()
