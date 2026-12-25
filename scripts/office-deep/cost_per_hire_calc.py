#!/usr/bin/env python3
# cost_per_hire_calc.py
# Source: original (written for this reference collection; not collected from an external project)
# Author: ai-agents-complete-reference contributors
# Licence: MIT
# Source URL: none (original work)
# Usage: python3 cost_per_hire_calc.py --help
# Safety: local only; no network, no deletion, no external commands, no secrets;
#         writes only to an explicit --output path, otherwise prints to stdout.
"""Compute cost per hire from recruiting spend.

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
    return f"cost per hire={a.recruiting_cost/max(a.hires,1):.2f}"

def main():
    p = argparse.ArgumentParser(description='Compute cost per hire from recruiting spend.')
    p.add_argument("--recruiting-cost", type=float, default=60000, help='Total recruiting cost')
    p.add_argument("--hires", type=int, default=15, help='Number of hires')
    p.add_argument("-o", "--output", help="Write result to this path instead of stdout")
    a = p.parse_args()
    emit(a, run(a))

if __name__ == "__main__":
    main()
