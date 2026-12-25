#!/usr/bin/env python3
# shipping_label_cost_batch_office.py
# Source: original (written for this reference collection; not collected from an external project)
# Author: ai-agents-complete-reference contributors
# Licence: MIT
# Source URL: none (original work)
# Usage: python3 shipping_label_cost_batch_office.py --help
# Safety: local only; no network, no deletion, no external commands, no secrets;
#         writes only to an explicit --output path, otherwise prints to stdout.
"""Compute batch shipping label cost with discount.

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
    gross=a.parcels*a.rate_per_parcel; net=gross*(1-a.discount_percent/100)
    return f"gross={gross:.2f}; after {a.discount_percent:g}% discount={net:.2f}"

def main():
    p = argparse.ArgumentParser(description='Compute batch shipping label cost with discount.')
    p.add_argument("--parcels", type=int, default=120, help='Parcels')
    p.add_argument("--rate-per-parcel", type=float, default=6.5, help='Rate per parcel')
    p.add_argument("--discount-percent", type=float, default=10, help='Volume discount percent')
    p.add_argument("-o", "--output", help="Write result to this path instead of stdout")
    a = p.parse_args()
    emit(a, run(a))

if __name__ == "__main__":
    main()
