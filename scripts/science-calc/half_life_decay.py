#!/usr/bin/env python3
# half_life_decay.py
# Source: original (written for this reference collection; not collected from an external project)
# Author: ai-agents-complete-reference contributors
# Licence: MIT
# Source URL: none (original work)
# Usage: python3 half_life_decay.py --help
# Safety: local only; no network, no deletion, no external commands, no secrets;
#         writes only to an explicit --output path, otherwise prints to stdout.
"""Compute remaining amount after radioactive / exponential decay.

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
    rem=a.initial*0.5**(a.time/max(a.half_life,1e-12))
    return f"remaining={rem:.6f} ({100*rem/max(a.initial,1e-12):.3f}% of initial)"

def main():
    p = argparse.ArgumentParser(description='Compute remaining amount after radioactive / exponential decay.')
    p.add_argument("--initial", type=float, default=100, help='Initial amount')
    p.add_argument("--half-life", type=float, default=5, help='Half-life (same unit as time)')
    p.add_argument("--time", type=float, default=15, help='Elapsed time')
    p.add_argument("-o", "--output", help="Write result to this path instead of stdout")
    a = p.parse_args()
    emit(a, run(a))

if __name__ == "__main__":
    main()
