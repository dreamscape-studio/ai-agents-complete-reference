#!/usr/bin/env python3
# reps_in_reserve_load.py
# Source: original (written for this reference collection; not collected from an external project)
# Author: ai-agents-complete-reference contributors
# Licence: MIT
# Source URL: none (original work)
# Usage: python3 reps_in_reserve_load.py --help
# Safety: local only; no network, no deletion, no external commands, no secrets;
#         writes only to an explicit --output path, otherwise prints to stdout.
"""Estimate load for a target reps-in-reserve using %1RM table.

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
    eff=a.reps+a.rir; pct=max(0.5,1-0.033*eff) if eff>1 else 1.0
    return f"effective reps={eff}; approx {pct*100:.1f}% of 1RM -> {a.one_rm_kg*pct:.1f} kg"

def main():
    p = argparse.ArgumentParser(description='Estimate load for a target reps-in-reserve using %1RM table.')
    p.add_argument("--one-rm-kg", type=float, default=140, help='One-rep max kg')
    p.add_argument("--reps", type=int, default=5, help='Planned reps')
    p.add_argument("--rir", type=int, default=2, help='Reps in reserve')
    p.add_argument("-o", "--output", help="Write result to this path instead of stdout")
    a = p.parse_args()
    emit(a, run(a))

if __name__ == "__main__":
    main()
