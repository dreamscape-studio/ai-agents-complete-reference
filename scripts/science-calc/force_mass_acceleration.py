#!/usr/bin/env python3
# force_mass_acceleration.py
# Source: original (written for this reference collection; not collected from an external project)
# Author: ai-agents-complete-reference contributors
# Licence: MIT
# Source URL: none (original work)
# Usage: python3 force_mass_acceleration.py --help
# Safety: local only; no network, no deletion, no external commands, no secrets;
#         writes only to an explicit --output path, otherwise prints to stdout.
"""Compute force from mass and acceleration (Newton's second law).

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
    f=a.mass_kg*a.acceleration
    return f"F = {a.mass_kg:g} kg * {a.acceleration:g} m/s^2 = {f:.4f} N"

def main():
    p = argparse.ArgumentParser(description="Compute force from mass and acceleration (Newton's second law).")
    p.add_argument("--mass-kg", type=float, default=10, help='Mass in kg')
    p.add_argument("--acceleration", type=float, default=3, help='Acceleration m/s^2')
    p.add_argument("-o", "--output", help="Write result to this path instead of stdout")
    a = p.parse_args()
    emit(a, run(a))

if __name__ == "__main__":
    main()
