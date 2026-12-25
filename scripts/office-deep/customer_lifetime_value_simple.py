#!/usr/bin/env python3
# customer_lifetime_value_simple.py
# Source: original (written for this reference collection; not collected from an external project)
# Author: ai-agents-complete-reference contributors
# Licence: MIT
# Source URL: none (original work)
# Usage: python3 customer_lifetime_value_simple.py --help
# Safety: local only; no network, no deletion, no external commands, no secrets;
#         writes only to an explicit --output path, otherwise prints to stdout.
"""Estimate customer lifetime value from margin and churn.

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
    months=100/max(a.monthly_churn_percent,1e-9); ltv=a.monthly_margin*months
    return f"expected lifetime={months:.1f} months; LTV approx {ltv:.2f}"

def main():
    p = argparse.ArgumentParser(description='Estimate customer lifetime value from margin and churn.')
    p.add_argument("--monthly-margin", type=float, default=40, help='Monthly gross margin per customer')
    p.add_argument("--monthly-churn-percent", type=float, default=4, help='Monthly churn percent')
    p.add_argument("-o", "--output", help="Write result to this path instead of stdout")
    a = p.parse_args()
    emit(a, run(a))

if __name__ == "__main__":
    main()
