#!/usr/bin/env python3
# marathon_finish_time_pace.py
# Source: original (written for this reference collection; not collected from an external project)
# Author: ai-agents-complete-reference contributors
# Licence: MIT
# Source URL: none (original work)
# Usage: python3 marathon_finish_time_pace.py --help
# Safety: local only; no network, no deletion, no external commands, no secrets;
#         writes only to an explicit --output path, otherwise prints to stdout.
"""Predict marathon finish time from a steady pace.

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
    total=a.pace_min_per_km*42.195; h=int(total//60); m=total-h*60
    return f"marathon at {a.pace_min_per_km:g} min/km approx {h}h {m:.2f}m"

def main():
    p = argparse.ArgumentParser(description='Predict marathon finish time from a steady pace.')
    p.add_argument("--pace-min-per-km", type=float, default=5.5, help='Pace minutes per km')
    p.add_argument("-o", "--output", help="Write result to this path instead of stdout")
    a = p.parse_args()
    emit(a, run(a))

if __name__ == "__main__":
    main()
