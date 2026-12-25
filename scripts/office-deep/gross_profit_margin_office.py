#!/usr/bin/env python3
# gross_profit_margin_office.py
# Source: original (written for this reference collection; not collected from an external project)
# Author: ai-agents-complete-reference contributors
# Licence: MIT
# Source URL: none (original work)
# Usage: python3 gross_profit_margin_office.py --help
# Safety: local only; no network, no deletion, no external commands, no secrets;
#         writes only to an explicit --output path, otherwise prints to stdout.
"""Compute gross profit and margin.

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
    gp=a.revenue-a.cogs; margin=100*gp/max(a.revenue,1e-9)
    return f"gross profit={gp:.2f}; gross margin={margin:.2f}%"

def main():
    p = argparse.ArgumentParser(description='Compute gross profit and margin.')
    p.add_argument("--revenue", type=float, default=250000, help='Revenue')
    p.add_argument("--cogs", type=float, default=160000, help='Cost of goods sold')
    p.add_argument("-o", "--output", help="Write result to this path instead of stdout")
    a = p.parse_args()
    emit(a, run(a))

if __name__ == "__main__":
    main()
