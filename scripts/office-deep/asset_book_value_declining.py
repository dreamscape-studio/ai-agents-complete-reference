#!/usr/bin/env python3
# asset_book_value_declining.py
# Source: original (written for this reference collection; not collected from an external project)
# Author: ai-agents-complete-reference contributors
# Licence: MIT
# Source URL: none (original work)
# Usage: python3 asset_book_value_declining.py --help
# Safety: local only; no network, no deletion, no external commands, no secrets;
#         writes only to an explicit --output path, otherwise prints to stdout.
"""Declining-balance book value after N years.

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
    value=a.asset_cost*(1-a.rate_percent/100)**a.years
    return f"book value after {a.years:g} years approx {value:.2f}"

def main():
    p = argparse.ArgumentParser(description='Declining-balance book value after N years.')
    p.add_argument("--asset-cost", type=float, default=50000, help='Asset cost')
    p.add_argument("--rate-percent", type=float, default=20, help='Annual depreciation percent')
    p.add_argument("--years", type=float, default=3, help='Years elapsed')
    p.add_argument("-o", "--output", help="Write result to this path instead of stdout")
    a = p.parse_args()
    emit(a, run(a))

if __name__ == "__main__":
    main()
