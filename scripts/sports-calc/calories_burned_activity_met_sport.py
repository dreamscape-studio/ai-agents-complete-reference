#!/usr/bin/env python3
# calories_burned_activity_met_sport.py
# Source: original (written for this reference collection; not collected from an external project)
# Author: ai-agents-complete-reference contributors
# Licence: MIT
# Source URL: none (original work)
# Usage: python3 calories_burned_activity_met_sport.py --help
# Safety: local only; no network, no deletion, no external commands, no secrets;
#         writes only to an explicit --output path, otherwise prints to stdout.
"""Estimate calories burned using MET values.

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
    kcal=a.met*a.weight_kg*(a.minutes/60)
    return f"approx {kcal:.1f} kcal burned"

def main():
    p = argparse.ArgumentParser(description='Estimate calories burned using MET values.')
    p.add_argument("--met", type=float, default=8, help='MET value of activity')
    p.add_argument("--weight-kg", type=float, default=75, help='Body weight kg')
    p.add_argument("--minutes", type=float, default=45, help='Duration minutes')
    p.add_argument("-o", "--output", help="Write result to this path instead of stdout")
    a = p.parse_args()
    emit(a, run(a))

if __name__ == "__main__":
    main()
