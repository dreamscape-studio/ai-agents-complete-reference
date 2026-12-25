#!/usr/bin/env python3
# circle_geometry_calculator.py
# Source: original (written for this reference collection; not collected from an external project)
# Author: ai-agents-complete-reference contributors
# Licence: MIT
# Source URL: none (original work)
# Usage: python3 circle_geometry_calculator.py --help
# Safety: local only; no network, no deletion, no external commands, no secrets;
#         writes only to an explicit --output path, otherwise prints to stdout.
"""Circumference and area of a circle from its radius.

Safety: reads local input only, makes no network calls, runs no external
commands, asks for no secrets, and writes only when --output is given.
"""
import argparse, sys
from pathlib import Path
import math

def emit(args, out):
    if not out.endswith("\n"):
        out += "\n"
    if getattr(args, "output", None):
        Path(args.output).write_text(out, encoding="utf-8")
    else:
        sys.stdout.write(out)

def run(a):
    if a.radius < 0:
        raise SystemExit("error: radius must not be negative")
    return ("diameter: %.4f\ncircumference: %.4f\narea: %.4f"
            % (2 * a.radius, 2 * math.pi * a.radius, math.pi * a.radius ** 2))

def main():
    p = argparse.ArgumentParser(description='Circumference and area of a circle from its radius.')
    p.add_argument("radius", type=float, help="Radius")
    p.add_argument("-o", "--output", help="Write result to this path instead of stdout")
    a = p.parse_args()
    emit(a, run(a))

if __name__ == "__main__":
    main()
