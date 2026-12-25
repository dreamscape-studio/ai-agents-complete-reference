#!/usr/bin/env python3
# work_power_calc.py
# Source: original (written for this reference collection; not collected from an external project)
# Author: ai-agents-complete-reference contributors
# Licence: MIT
# Source URL: none (original work)
# Usage: python3 work_power_calc.py --help
# Safety: local only; no network, no deletion, no external commands, no secrets;
#         writes only to an explicit --output path, otherwise prints to stdout.
"""Compute mechanical work and average power.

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
    w=a.force_n*a.distance_m; p=w/max(a.seconds,1e-12)
    return f"work={w:.4f} J; average power={p:.4f} W ({p/745.7:.4f} hp)"

def main():
    p = argparse.ArgumentParser(description='Compute mechanical work and average power.')
    p.add_argument("--force-n", type=float, default=100, help='Force in newtons')
    p.add_argument("--distance-m", type=float, default=20, help='Distance in metres')
    p.add_argument("--seconds", type=float, default=10, help='Time in seconds')
    p.add_argument("-o", "--output", help="Write result to this path instead of stdout")
    a = p.parse_args()
    emit(a, run(a))

if __name__ == "__main__":
    main()
