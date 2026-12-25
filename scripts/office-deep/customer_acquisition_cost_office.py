#!/usr/bin/env python3
# customer_acquisition_cost_office.py
# Source: original (written for this reference collection; not collected from an external project)
# Author: ai-agents-complete-reference contributors
# Licence: MIT
# Source URL: none (original work)
# Usage: python3 customer_acquisition_cost_office.py --help
# Safety: local only; no network, no deletion, no external commands, no secrets;
#         writes only to an explicit --output path, otherwise prints to stdout.
"""Compute customer acquisition cost (CAC).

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
    return f"CAC={a.marketing_spend/max(a.new_customers,1):.2f} per customer"

def main():
    p = argparse.ArgumentParser(description='Compute customer acquisition cost (CAC).')
    p.add_argument("--marketing-spend", type=float, default=120000, help='Marketing+sales spend')
    p.add_argument("--new-customers", type=int, default=800, help='New customers')
    p.add_argument("-o", "--output", help="Write result to this path instead of stdout")
    a = p.parse_args()
    emit(a, run(a))

if __name__ == "__main__":
    main()
