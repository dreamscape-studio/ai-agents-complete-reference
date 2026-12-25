#!/usr/bin/env python3
# kinetic_energy_calc.py
# Source: original (written for this reference collection; not collected from an external project)
# Author: ai-agents-complete-reference contributors
# Licence: MIT
# Source URL: none (original work)
# Usage: python3 kinetic_energy_calc.py --help
# Safety: local only; no network, no deletion, no external commands, no secrets;
#         writes only to an explicit --output path, otherwise prints to stdout.
"""Compute kinetic energy from mass and speed.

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
    ke=0.5*a.mass_kg*a.speed_ms**2
    return f"KE = 0.5*{a.mass_kg:g}*{a.speed_ms:g}^2 = {ke:.4f} J"

def main():
    p = argparse.ArgumentParser(description='Compute kinetic energy from mass and speed.')
    p.add_argument("--mass-kg", type=float, default=2, help='Mass in kg')
    p.add_argument("--speed-ms", type=float, default=10, help='Speed in m/s')
    p.add_argument("-o", "--output", help="Write result to this path instead of stdout")
    a = p.parse_args()
    emit(a, run(a))

if __name__ == "__main__":
    main()
