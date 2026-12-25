#!/usr/bin/env python3
# software_licence_renewal_prorate.py
# Source: original (written for this reference collection; not collected from an external project)
# Author: ai-agents-complete-reference contributors
# Licence: MIT
# Source URL: none (original work)
# Usage: python3 software_licence_renewal_prorate.py --help
# Safety: local only; no network, no deletion, no external commands, no secrets;
#         writes only to an explicit --output path, otherwise prints to stdout.
"""Prorate a licence renewal for a partial period.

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
    cost=a.annual_cost*a.months_used/12
    return f"prorated cost for {a.months_used:g} months={cost:.2f} (monthly={a.annual_cost/12:.2f})"

def main():
    p = argparse.ArgumentParser(description='Prorate a licence renewal for a partial period.')
    p.add_argument("--annual-cost", type=float, default=12000, help='Annual licence cost')
    p.add_argument("--months-used", type=float, default=7, help='Months to cover')
    p.add_argument("-o", "--output", help="Write result to this path instead of stdout")
    a = p.parse_args()
    emit(a, run(a))

if __name__ == "__main__":
    main()
