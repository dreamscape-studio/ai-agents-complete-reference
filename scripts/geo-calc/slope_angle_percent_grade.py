#!/usr/bin/env python3
# slope_angle_percent_grade.py
# Source: original (written for this reference collection; not collected from an external project)
# Author: ai-agents-complete-reference contributors
# Licence: MIT
# Source URL: none (original work)
# Usage: python3 slope_angle_percent_grade.py --help
# Safety: local only; no network, no deletion, no external commands, no secrets;
#         writes only to an explicit --output path, otherwise prints to stdout.
"""Convert slope angle to percent grade and ratio.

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
    grade=math.tan(math.radians(a.angle_deg))*100
    return f"{a.angle_deg:g} degrees = {grade:.2f}% grade = 1 in {100/max(grade,1e-9):.2f}"

def main():
    p = argparse.ArgumentParser(description='Convert slope angle to percent grade and ratio.')
    p.add_argument("--angle-deg", type=float, default=10, help='Slope angle degrees')
    p.add_argument("-o", "--output", help="Write result to this path instead of stdout")
    a = p.parse_args()
    emit(a, run(a))

if __name__ == "__main__":
    main()
