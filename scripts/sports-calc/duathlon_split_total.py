#!/usr/bin/env python3
# duathlon_split_total.py
# Source: original (written for this reference collection; not collected from an external project)
# Author: ai-agents-complete-reference contributors
# Licence: MIT
# Source URL: none (original work)
# Usage: python3 duathlon_split_total.py --help
# Safety: local only; no network, no deletion, no external commands, no secrets;
#         writes only to an explicit --output path, otherwise prints to stdout.
"""Total duathlon time and average pace.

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
    dist=a.run1_km+a.bike_km+a.run2_km
    return f"total distance={dist:g} km; overall average={dist/max(a.total_minutes/60,1e-9):.2f} km/h"

def main():
    p = argparse.ArgumentParser(description='Total duathlon time and average pace.')
    p.add_argument("--run1-km", type=float, default=5, help='First run km')
    p.add_argument("--bike-km", type=float, default=20, help='Bike km')
    p.add_argument("--run2-km", type=float, default=2.5, help='Second run km')
    p.add_argument("--total-minutes", type=float, default=75, help='Total minutes')
    p.add_argument("-o", "--output", help="Write result to this path instead of stdout")
    a = p.parse_args()
    emit(a, run(a))

if __name__ == "__main__":
    main()
