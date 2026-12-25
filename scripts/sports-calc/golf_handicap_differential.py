#!/usr/bin/env python3
# golf_handicap_differential.py
# Source: original (written for this reference collection; not collected from an external project)
# Author: ai-agents-complete-reference contributors
# Licence: MIT
# Source URL: none (original work)
# Usage: python3 golf_handicap_differential.py --help
# Safety: local only; no network, no deletion, no external commands, no secrets;
#         writes only to an explicit --output path, otherwise prints to stdout.
"""Compute a golf handicap differential for one round.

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
    diff=(a.score-a.course_rating)*113/max(a.slope,1e-9)
    return f"handicap differential={diff:.2f}"

def main():
    p = argparse.ArgumentParser(description='Compute a golf handicap differential for one round.')
    p.add_argument("--score", type=float, default=88, help='Gross score')
    p.add_argument("--course-rating", type=float, default=71.5, help='Course rating')
    p.add_argument("--slope", type=float, default=128, help='Slope rating')
    p.add_argument("-o", "--output", help="Write result to this path instead of stdout")
    a = p.parse_args()
    emit(a, run(a))

if __name__ == "__main__":
    main()
