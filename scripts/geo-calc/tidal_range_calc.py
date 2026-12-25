#!/usr/bin/env python3
# tidal_range_calc.py
# Source: original (written for this reference collection; not collected from an external project)
# Author: ai-agents-complete-reference contributors
# Licence: MIT
# Source URL: none (original work)
# Usage: python3 tidal_range_calc.py --help
# Safety: local only; no network, no deletion, no external commands, no secrets;
#         writes only to an explicit --output path, otherwise prints to stdout.
"""Compute tidal range and mid-tide level.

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
    rng=a.high_tide_m-a.low_tide_m
    return f"tidal range={rng:.2f} m; mid-tide level={(a.high_tide_m+a.low_tide_m)/2:.2f} m"

def main():
    p = argparse.ArgumentParser(description='Compute tidal range and mid-tide level.')
    p.add_argument("--high-tide-m", type=float, default=4.8, help='High tide height m')
    p.add_argument("--low-tide-m", type=float, default=0.9, help='Low tide height m')
    p.add_argument("-o", "--output", help="Write result to this path instead of stdout")
    a = p.parse_args()
    emit(a, run(a))

if __name__ == "__main__":
    main()
