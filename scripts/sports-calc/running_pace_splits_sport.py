#!/usr/bin/env python3
# running_pace_splits_sport.py
# Source: original (written for this reference collection; not collected from an external project)
# Author: ai-agents-complete-reference contributors
# Licence: MIT
# Source URL: none (original work)
# Usage: python3 running_pace_splits_sport.py --help
# Safety: local only; no network, no deletion, no external commands, no secrets;
#         writes only to an explicit --output path, otherwise prints to stdout.
"""Compute per-kilometre splits for a target race time.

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
    pace=a.target_minutes/max(a.distance_km,1e-9); m=int(pace); s=(pace-m)*60
    return f"pace={m}:{s:05.2f} per km; speed={a.distance_km/max(a.target_minutes/60,1e-9):.2f} km/h"

def main():
    p = argparse.ArgumentParser(description='Compute per-kilometre splits for a target race time.')
    p.add_argument("--distance-km", type=float, default=10, help='Race distance km')
    p.add_argument("--target-minutes", type=float, default=50, help='Target time minutes')
    p.add_argument("-o", "--output", help="Write result to this path instead of stdout")
    a = p.parse_args()
    emit(a, run(a))

if __name__ == "__main__":
    main()
