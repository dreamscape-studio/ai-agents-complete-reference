#!/usr/bin/env python3
# invoice_late_fee_calc.py
# Source: original (written for this reference collection; not collected from an external project)
# Author: ai-agents-complete-reference contributors
# Licence: MIT
# Source URL: none (original work)
# Usage: python3 invoice_late_fee_calc.py --help
# Safety: local only; no network, no deletion, no external commands, no secrets;
#         writes only to an explicit --output path, otherwise prints to stdout.
"""Compute late fee and total on an overdue invoice.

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
    fee=a.amount*a.annual_rate_percent/100*a.days_late/365
    return f"late fee={fee:.2f}; total due={a.amount+fee:.2f}"

def main():
    p = argparse.ArgumentParser(description='Compute late fee and total on an overdue invoice.')
    p.add_argument("--amount", type=float, default=5000, help='Invoice amount')
    p.add_argument("--annual-rate-percent", type=float, default=12, help='Late interest % per year')
    p.add_argument("--days-late", type=int, default=45, help='Days late')
    p.add_argument("-o", "--output", help="Write result to this path instead of stdout")
    a = p.parse_args()
    emit(a, run(a))

if __name__ == "__main__":
    main()
