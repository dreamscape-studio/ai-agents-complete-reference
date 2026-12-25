#!/usr/bin/env python3
# average_velocity_sci.py
# Source: original (written for this reference collection; not collected from an external project)
# Author: ai-agents-complete-reference contributors
# Licence: MIT
# Source URL: none (original work)
# Usage: python3 average_velocity_sci.py --help
# Safety: local only; no network, no deletion, no external commands, no secrets;
#         writes only to an explicit --output path, otherwise prints to stdout.
"""Compute average velocity and speed conversions.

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
    v=a.distance_m/max(a.seconds,1e-12)
    return f"velocity={v:.4f} m/s = {v*3.6:.3f} km/h = {v*2.23694:.3f} mph"

def main():
    p = argparse.ArgumentParser(description='Compute average velocity and speed conversions.')
    p.add_argument("--distance-m", type=float, default=1000, help='Distance metres')
    p.add_argument("--seconds", type=float, default=100, help='Time seconds')
    p.add_argument("-o", "--output", help="Write result to this path instead of stdout")
    a = p.parse_args()
    emit(a, run(a))

if __name__ == "__main__":
    main()
