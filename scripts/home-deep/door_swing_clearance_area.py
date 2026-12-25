#!/usr/bin/env python3
# door_swing_clearance_area.py
# Source: original (written for this reference collection; not collected from an external project)
# Author: ai-agents-complete-reference contributors
# Licence: MIT
# Source URL: none (original work)
# Usage: python3 door_swing_clearance_area.py --help
# Safety: local only; no network, no deletion, no external commands, no secrets;
#         writes only to an explicit --output path, otherwise prints to stdout.
"""Compute floor area swept by a swinging door.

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
    r=a.door_width_cm/100; area=(a.swing_degrees/360)*math.pi*r*r
    return f"swept area approx {area:.3f} m2"

def main():
    p = argparse.ArgumentParser(description='Compute floor area swept by a swinging door.')
    p.add_argument("--door-width-cm", type=float, default=90, help='Door width cm')
    p.add_argument("--swing-degrees", type=float, default=90, help='Swing angle degrees')
    p.add_argument("-o", "--output", help="Write result to this path instead of stdout")
    a = p.parse_args()
    emit(a, run(a))

if __name__ == "__main__":
    main()
