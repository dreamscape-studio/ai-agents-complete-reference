#!/usr/bin/env python3
# basketball_true_shooting.py
# Source: original (written for this reference collection; not collected from an external project)
# Author: ai-agents-complete-reference contributors
# Licence: MIT
# Source URL: none (original work)
# Usage: python3 basketball_true_shooting.py --help
# Safety: local only; no network, no deletion, no external commands, no secrets;
#         writes only to an explicit --output path, otherwise prints to stdout.
"""Compute basketball true shooting percentage.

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
    ts=a.points/max(2*(a.fga+0.44*a.fta),1e-9)*100
    return f"true shooting={ts:.2f}%"

def main():
    p = argparse.ArgumentParser(description='Compute basketball true shooting percentage.')
    p.add_argument("--points", type=float, default=28, help='Points scored')
    p.add_argument("--fga", type=float, default=18, help='Field goal attempts')
    p.add_argument("--fta", type=float, default=6, help='Free throw attempts')
    p.add_argument("-o", "--output", help="Write result to this path instead of stdout")
    a = p.parse_args()
    emit(a, run(a))

if __name__ == "__main__":
    main()
