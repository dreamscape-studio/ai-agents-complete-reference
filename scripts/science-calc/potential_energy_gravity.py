#!/usr/bin/env python3
# potential_energy_gravity.py
# Source: original (written for this reference collection; not collected from an external project)
# Author: ai-agents-complete-reference contributors
# Licence: MIT
# Source URL: none (original work)
# Usage: python3 potential_energy_gravity.py --help
# Safety: local only; no network, no deletion, no external commands, no secrets;
#         writes only to an explicit --output path, otherwise prints to stdout.
"""Compute gravitational potential energy m*g*h.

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
    pe=a.mass_kg*a.gravity*a.height_m
    return f"PE = {a.mass_kg:g}*{a.gravity:g}*{a.height_m:g} = {pe:.4f} J"

def main():
    p = argparse.ArgumentParser(description='Compute gravitational potential energy m*g*h.')
    p.add_argument("--mass-kg", type=float, default=5, help='Mass in kg')
    p.add_argument("--height-m", type=float, default=10, help='Height in metres')
    p.add_argument("--gravity", type=float, default=9.81, help='Gravity m/s^2')
    p.add_argument("-o", "--output", help="Write result to this path instead of stdout")
    a = p.parse_args()
    emit(a, run(a))

if __name__ == "__main__":
    main()
