#!/usr/bin/env python3
# depreciation_straight_line_office.py
# Source: original (written for this reference collection; not collected from an external project)
# Author: ai-agents-complete-reference contributors
# Licence: MIT
# Source URL: none (original work)
# Usage: python3 depreciation_straight_line_office.py --help
# Safety: local only; no network, no deletion, no external commands, no secrets;
#         writes only to an explicit --output path, otherwise prints to stdout.
"""Straight-line depreciation schedule summary.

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
    annual=(a.asset_cost-a.salvage_value)/max(a.life_years,1e-9)
    return f"annual depreciation={annual:.2f}; monthly={annual/12:.2f}"

def main():
    p = argparse.ArgumentParser(description='Straight-line depreciation schedule summary.')
    p.add_argument("--asset-cost", type=float, default=50000, help='Asset cost')
    p.add_argument("--salvage-value", type=float, default=5000, help='Salvage value')
    p.add_argument("--life-years", type=float, default=5, help='Useful life years')
    p.add_argument("-o", "--output", help="Write result to this path instead of stdout")
    a = p.parse_args()
    emit(a, run(a))

if __name__ == "__main__":
    main()
