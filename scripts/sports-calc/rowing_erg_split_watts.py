#!/usr/bin/env python3
# rowing_erg_split_watts.py
# Source: original (written for this reference collection; not collected from an external project)
# Author: ai-agents-complete-reference contributors
# Licence: MIT
# Source URL: none (original work)
# Usage: python3 rowing_erg_split_watts.py --help
# Safety: local only; no network, no deletion, no external commands, no secrets;
#         writes only to an explicit --output path, otherwise prints to stdout.
"""Convert rowing erg split to watts and pace.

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
    pace=a.split_seconds_per_500m/500; watts=2.80/max(pace**3,1e-12)
    return f"split {a.split_seconds_per_500m:g}s/500m = {watts:.1f} W; 2000m time={a.split_seconds_per_500m*4/60:.2f} min"

def main():
    p = argparse.ArgumentParser(description='Convert rowing erg split to watts and pace.')
    p.add_argument("--split-seconds-per-500m", type=float, default=120, help='Split seconds per 500 m')
    p.add_argument("-o", "--output", help="Write result to this path instead of stdout")
    a = p.parse_args()
    emit(a, run(a))

if __name__ == "__main__":
    main()
