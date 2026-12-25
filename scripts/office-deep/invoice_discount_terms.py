#!/usr/bin/env python3
# invoice_discount_terms.py
# Source: original (written for this reference collection; not collected from an external project)
# Author: ai-agents-complete-reference contributors
# Licence: MIT
# Source URL: none (original work)
# Usage: python3 invoice_discount_terms.py --help
# Safety: local only; no network, no deletion, no external commands, no secrets;
#         writes only to an explicit --output path, otherwise prints to stdout.
"""Evaluate early-payment discount terms like 2/10 net 30.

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
    save=a.amount*a.discount_percent/100; days=max(a.net_days-a.discount_days,1)
    annual=(a.discount_percent/max(100-a.discount_percent,1e-9))*(365/days)*100
    return f"pay {a.amount-save:.2f} within {a.discount_days} days, saving {save:.2f}; annualised cost of skipping discount approx {annual:.2f}%"

def main():
    p = argparse.ArgumentParser(description='Evaluate early-payment discount terms like 2/10 net 30.')
    p.add_argument("--amount", type=float, default=10000, help='Invoice amount')
    p.add_argument("--discount-percent", type=float, default=2, help='Discount percent')
    p.add_argument("--discount-days", type=int, default=10, help='Discount days')
    p.add_argument("--net-days", type=int, default=30, help='Net days')
    p.add_argument("-o", "--output", help="Write result to this path instead of stdout")
    a = p.parse_args()
    emit(a, run(a))

if __name__ == "__main__":
    main()
