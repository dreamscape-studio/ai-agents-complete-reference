#!/usr/bin/env python3
# strength_to_weight_ratio.py
# Source: original (written for this reference collection; not collected from an external project)
# Author: ai-agents-complete-reference contributors
# Licence: MIT
# Source URL: none (original work)
# Usage: python3 strength_to_weight_ratio.py --help
# Safety: local only; no network, no deletion, no external commands, no secrets;
#         writes only to an explicit --output path, otherwise prints to stdout.
"""Compute lift-to-bodyweight ratio and rating band.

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
    r=a.lift_kg/max(a.bodyweight_kg,1e-9)
    band="beginner" if r<1 else ("intermediate" if r<1.5 else ("advanced" if r<2 else "elite-level"))
    return f"ratio={r:.3f}x bodyweight ({band} band, rough guide)"

def main():
    p = argparse.ArgumentParser(description='Compute lift-to-bodyweight ratio and rating band.')
    p.add_argument("--lift-kg", type=float, default=140, help='Lift kg')
    p.add_argument("--bodyweight-kg", type=float, default=80, help='Bodyweight kg')
    p.add_argument("-o", "--output", help="Write result to this path instead of stdout")
    a = p.parse_args()
    emit(a, run(a))

if __name__ == "__main__":
    main()
