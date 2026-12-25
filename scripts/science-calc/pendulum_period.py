#!/usr/bin/env python3
# pendulum_period.py
# Source: original (written for this reference collection; not collected from an external project)
# Author: ai-agents-complete-reference contributors
# Licence: MIT
# Source URL: none (original work)
# Usage: python3 pendulum_period.py --help
# Safety: local only; no network, no deletion, no external commands, no secrets;
#         writes only to an explicit --output path, otherwise prints to stdout.
"""Compute simple pendulum period and frequency.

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
    t=2*math.pi*math.sqrt(max(a.length_m,0)/max(a.gravity,1e-12))
    return f"period={t:.4f} s; frequency={1/max(t,1e-12):.4f} Hz"

def main():
    p = argparse.ArgumentParser(description='Compute simple pendulum period and frequency.')
    p.add_argument("--length-m", type=float, default=1, help='Pendulum length m')
    p.add_argument("--gravity", type=float, default=9.81, help='Gravity m/s^2')
    p.add_argument("-o", "--output", help="Write result to this path instead of stdout")
    a = p.parse_args()
    emit(a, run(a))

if __name__ == "__main__":
    main()
