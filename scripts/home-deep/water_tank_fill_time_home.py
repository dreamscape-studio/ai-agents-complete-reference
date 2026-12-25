#!/usr/bin/env python3
# water_tank_fill_time_home.py
# Source: original (written for this reference collection; not collected from an external project)
# Author: ai-agents-complete-reference contributors
# Licence: MIT
# Source URL: none (original work)
# Usage: python3 water_tank_fill_time_home.py --help
# Safety: local only; no network, no deletion, no external commands, no secrets;
#         writes only to an explicit --output path, otherwise prints to stdout.
"""Compute time to fill a tank at a given flow rate.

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
    mins=a.tank_litres/max(a.flow_litres_per_min,1e-9)
    return f"fill time={mins:.1f} min ({mins/60:.2f} h)"

def main():
    p = argparse.ArgumentParser(description='Compute time to fill a tank at a given flow rate.')
    p.add_argument("--tank-litres", type=float, default=1000, help='Tank volume litres')
    p.add_argument("--flow-litres-per-min", type=float, default=20, help='Flow litres/min')
    p.add_argument("-o", "--output", help="Write result to this path instead of stdout")
    a = p.parse_args()
    emit(a, run(a))

if __name__ == "__main__":
    main()
