#!/usr/bin/env python3
# molarity_solution.py
# Source: original (written for this reference collection; not collected from an external project)
# Author: ai-agents-complete-reference contributors
# Licence: MIT
# Source URL: none (original work)
# Usage: python3 molarity_solution.py --help
# Safety: local only; no network, no deletion, no external commands, no secrets;
#         writes only to an explicit --output path, otherwise prints to stdout.
"""Compute molarity and grams needed for a solution.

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
    m=a.moles/max(a.volume_l,1e-12)
    return f"molarity={m:.4f} mol/L; solute mass={a.moles*a.molar_mass:.3f} g"

def main():
    p = argparse.ArgumentParser(description='Compute molarity and grams needed for a solution.')
    p.add_argument("--moles", type=float, default=0.5, help='Moles of solute')
    p.add_argument("--volume-l", type=float, default=2, help='Solution volume litres')
    p.add_argument("--molar-mass", type=float, default=58.44, help='Molar mass g/mol')
    p.add_argument("-o", "--output", help="Write result to this path instead of stdout")
    a = p.parse_args()
    emit(a, run(a))

if __name__ == "__main__":
    main()
