#!/usr/bin/env python3
# rain_barrel_collection.py
# Source: original (written for this reference collection; not collected from an external project)
# Author: ai-agents-complete-reference contributors
# Licence: MIT
# Source URL: none (original work)
# Usage: python3 rain_barrel_collection.py --help
# Safety: local only; no network, no deletion, no external commands, no secrets;
#         writes only to an explicit --output path, otherwise prints to stdout.
"""Estimate rainwater collected from a roof.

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
    litres=a.roof_area_m2*a.rainfall_mm*a.runoff_factor
    return f"collected approx {litres:.0f} L"

def main():
    p = argparse.ArgumentParser(description='Estimate rainwater collected from a roof.')
    p.add_argument("--roof-area-m2", type=float, default=80, help='Roof area m2')
    p.add_argument("--rainfall-mm", type=float, default=25, help='Rainfall mm')
    p.add_argument("--runoff-factor", type=float, default=0.85, help='Runoff factor 0-1')
    p.add_argument("-o", "--output", help="Write result to this path instead of stdout")
    a = p.parse_args()
    emit(a, run(a))

if __name__ == "__main__":
    main()
