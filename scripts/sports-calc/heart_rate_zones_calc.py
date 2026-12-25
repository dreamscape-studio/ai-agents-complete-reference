#!/usr/bin/env python3
# heart_rate_zones_calc.py
# Source: original (written for this reference collection; not collected from an external project)
# Author: ai-agents-complete-reference contributors
# Licence: MIT
# Source URL: none (original work)
# Usage: python3 heart_rate_zones_calc.py --help
# Safety: local only; no network, no deletion, no external commands, no secrets;
#         writes only to an explicit --output path, otherwise prints to stdout.
"""Compute five heart-rate training zones from max HR.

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
    lines=[]
    for i,(lo,hi) in enumerate([(0.5,0.6),(0.6,0.7),(0.7,0.8),(0.8,0.9),(0.9,1.0)],1):
        a1=a.resting_hr+(a.max_hr-a.resting_hr)*lo; a2=a.resting_hr+(a.max_hr-a.resting_hr)*hi
        lines.append(f"zone {i}: {a1:.0f}-{a2:.0f} bpm")
    return "\n".join(lines)

def main():
    p = argparse.ArgumentParser(description='Compute five heart-rate training zones from max HR.')
    p.add_argument("--max-hr", type=float, default=190, help='Maximum heart rate bpm')
    p.add_argument("--resting-hr", type=float, default=60, help='Resting heart rate bpm')
    p.add_argument("-o", "--output", help="Write result to this path instead of stdout")
    a = p.parse_args()
    emit(a, run(a))

if __name__ == "__main__":
    main()
