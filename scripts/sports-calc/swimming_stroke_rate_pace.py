#!/usr/bin/env python3
# swimming_stroke_rate_pace.py
# Source: original (written for this reference collection; not collected from an external project)
# Author: ai-agents-complete-reference contributors
# Licence: MIT
# Source URL: none (original work)
# Usage: python3 swimming_stroke_rate_pace.py --help
# Safety: local only; no network, no deletion, no external commands, no secrets;
#         writes only to an explicit --output path, otherwise prints to stdout.
"""Compute swim pace from stroke rate and stroke length.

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
    speed=a.strokes_per_min*a.metres_per_stroke; pace100=100/max(speed,1e-9)
    return f"speed={speed:.1f} m/min; pace={pace100:.2f} min/100m"

def main():
    p = argparse.ArgumentParser(description='Compute swim pace from stroke rate and stroke length.')
    p.add_argument("--strokes-per-min", type=float, default=60, help='Strokes per minute')
    p.add_argument("--metres-per-stroke", type=float, default=1.4, help='Metres per stroke')
    p.add_argument("-o", "--output", help="Write result to this path instead of stdout")
    a = p.parse_args()
    emit(a, run(a))

if __name__ == "__main__":
    main()
