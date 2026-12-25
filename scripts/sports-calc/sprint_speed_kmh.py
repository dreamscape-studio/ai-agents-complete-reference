#!/usr/bin/env python3
# sprint_speed_kmh.py
# Source: original (written for this reference collection; not collected from an external project)
# Author: ai-agents-complete-reference contributors
# Licence: MIT
# Source URL: none (original work)
# Usage: python3 sprint_speed_kmh.py --help
# Safety: local only; no network, no deletion, no external commands, no secrets;
#         writes only to an explicit --output path, otherwise prints to stdout.
"""Compute sprint average speed and 10 m split pace.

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
    v=a.distance_m/max(a.seconds,1e-9)
    return f"average speed={v:.3f} m/s = {v*3.6:.2f} km/h; per 10 m={a.seconds/max(a.distance_m/10,1e-9):.3f} s"

def main():
    p = argparse.ArgumentParser(description='Compute sprint average speed and 10 m split pace.')
    p.add_argument("--distance-m", type=float, default=100, help='Distance metres')
    p.add_argument("--seconds", type=float, default=12, help='Time seconds')
    p.add_argument("-o", "--output", help="Write result to this path instead of stdout")
    a = p.parse_args()
    emit(a, run(a))

if __name__ == "__main__":
    main()
