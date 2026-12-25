#!/usr/bin/env python3
# darts_three_dart_average.py
# Source: original (written for this reference collection; not collected from an external project)
# Author: ai-agents-complete-reference contributors
# Licence: MIT
# Source URL: none (original work)
# Usage: python3 darts_three_dart_average.py --help
# Safety: local only; no network, no deletion, no external commands, no secrets;
#         writes only to an explicit --output path, otherwise prints to stdout.
"""Compute darts three-dart average and checkout rate.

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
    avg=a.points_scored/max(a.darts_thrown,1)*3; co=100*a.checkouts_hit/max(a.checkout_attempts,1)
    return f"three-dart average={avg:.2f}; checkout rate={co:.1f}%"

def main():
    p = argparse.ArgumentParser(description='Compute darts three-dart average and checkout rate.')
    p.add_argument("--points-scored", type=int, default=1250, help='Total points scored')
    p.add_argument("--darts-thrown", type=int, default=60, help='Darts thrown')
    p.add_argument("--checkouts-hit", type=int, default=4, help='Checkouts hit')
    p.add_argument("--checkout-attempts", type=int, default=11, help='Checkout attempts')
    p.add_argument("-o", "--output", help="Write result to this path instead of stdout")
    a = p.parse_args()
    emit(a, run(a))

if __name__ == "__main__":
    main()
