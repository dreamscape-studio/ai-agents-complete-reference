#!/usr/bin/env python3
# subscription_seats_cost_annual.py
# Source: original (written for this reference collection; not collected from an external project)
# Author: ai-agents-complete-reference contributors
# Licence: MIT
# Source URL: none (original work)
# Usage: python3 subscription_seats_cost_annual.py --help
# Safety: local only; no network, no deletion, no external commands, no secrets;
#         writes only to an explicit --output path, otherwise prints to stdout.
"""Compute annual SaaS seat cost with growth.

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
    avg_seats=a.seats*(1+a.growth_percent/200); annual=avg_seats*a.monthly_per_seat*12
    return f"average seats approx {avg_seats:.1f}; annual cost approx {annual:.2f}"

def main():
    p = argparse.ArgumentParser(description='Compute annual SaaS seat cost with growth.')
    p.add_argument("--seats", type=int, default=40, help='Seats')
    p.add_argument("--monthly-per-seat", type=float, default=15, help='Monthly price per seat')
    p.add_argument("--growth-percent", type=float, default=10, help='Seat growth percent over year')
    p.add_argument("-o", "--output", help="Write result to this path instead of stdout")
    a = p.parse_args()
    emit(a, run(a))

if __name__ == "__main__":
    main()
