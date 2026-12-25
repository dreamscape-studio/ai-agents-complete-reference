#!/usr/bin/env python3
# employee_turnover_rate.py
# Source: original (written for this reference collection; not collected from an external project)
# Author: ai-agents-complete-reference contributors
# Licence: MIT
# Source URL: none (original work)
# Usage: python3 employee_turnover_rate.py --help
# Safety: local only; no network, no deletion, no external commands, no secrets;
#         writes only to an explicit --output path, otherwise prints to stdout.
"""Compute employee turnover rate for a period.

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
    rate=100*a.leavers/max(a.avg_headcount,1e-9)
    return f"turnover rate={rate:.2f}%"

def main():
    p = argparse.ArgumentParser(description='Compute employee turnover rate for a period.')
    p.add_argument("--leavers", type=int, default=12, help='Leavers in period')
    p.add_argument("--avg-headcount", type=float, default=120, help='Average headcount')
    p.add_argument("-o", "--output", help="Write result to this path instead of stdout")
    a = p.parse_args()
    emit(a, run(a))

if __name__ == "__main__":
    main()
