#!/usr/bin/env python3
# momentum_calc.py
# Source: original (written for this reference collection; not collected from an external project)
# Author: ai-agents-complete-reference contributors
# Licence: MIT
# Source URL: none (original work)
# Usage: python3 momentum_calc.py --help
# Safety: local only; no network, no deletion, no external commands, no secrets;
#         writes only to an explicit --output path, otherwise prints to stdout.
"""Compute linear momentum and impulse for a time interval.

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
    p=a.mass_kg*a.speed_ms; j=a.force_n*a.seconds
    return f"momentum p={p:.4f} kg*m/s; impulse J={j:.4f} N*s; delta-v={j/max(a.mass_kg,1e-12):.4f} m/s"

def main():
    p = argparse.ArgumentParser(description='Compute linear momentum and impulse for a time interval.')
    p.add_argument("--mass-kg", type=float, default=2, help='Mass in kg')
    p.add_argument("--speed-ms", type=float, default=15, help='Speed in m/s')
    p.add_argument("--seconds", type=float, default=2, help='Force duration s')
    p.add_argument("--force-n", type=float, default=5, help='Applied force N')
    p.add_argument("-o", "--output", help="Write result to this path instead of stdout")
    a = p.parse_args()
    emit(a, run(a))

if __name__ == "__main__":
    main()
