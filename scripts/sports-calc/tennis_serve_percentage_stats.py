#!/usr/bin/env python3
# tennis_serve_percentage_stats.py
# Source: original (written for this reference collection; not collected from an external project)
# Author: ai-agents-complete-reference contributors
# Licence: MIT
# Source URL: none (original work)
# Usage: python3 tennis_serve_percentage_stats.py --help
# Safety: local only; no network, no deletion, no external commands, no secrets;
#         writes only to an explicit --output path, otherwise prints to stdout.
"""Compute tennis first-serve and points-won percentages.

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
    pct=100*a.first_serves_in/max(a.first_serves_total,1); won=100*a.points_won/max(a.first_serves_in,1)
    return f"first serve={pct:.1f}%; points won on first serve={won:.1f}%"

def main():
    p = argparse.ArgumentParser(description='Compute tennis first-serve and points-won percentages.')
    p.add_argument("--first-serves-in", type=int, default=58, help='First serves in')
    p.add_argument("--first-serves-total", type=int, default=90, help='First serves attempted')
    p.add_argument("--points-won", type=int, default=42, help='Points won on first serve')
    p.add_argument("-o", "--output", help="Write result to this path instead of stdout")
    a = p.parse_args()
    emit(a, run(a))

if __name__ == "__main__":
    main()
