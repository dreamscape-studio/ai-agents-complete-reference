#!/usr/bin/env python3
# resistor_series_parallel.py
# Source: original (written for this reference collection; not collected from an external project)
# Author: ai-agents-complete-reference contributors
# Licence: MIT
# Source URL: none (original work)
# Usage: python3 resistor_series_parallel.py --help
# Safety: local only; no network, no deletion, no external commands, no secrets;
#         writes only to an explicit --output path, otherwise prints to stdout.
"""Combine two resistors in series and in parallel.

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
    series=a.r1+a.r2; par=(a.r1*a.r2)/max(a.r1+a.r2,1e-12)
    return f"series={series:.4f} ohm; parallel={par:.4f} ohm"

def main():
    p = argparse.ArgumentParser(description='Combine two resistors in series and in parallel.')
    p.add_argument("--r1", type=float, default=100, help='First resistance ohm')
    p.add_argument("--r2", type=float, default=200, help='Second resistance ohm')
    p.add_argument("-o", "--output", help="Write result to this path instead of stdout")
    a = p.parse_args()
    emit(a, run(a))

if __name__ == "__main__":
    main()
