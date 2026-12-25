#!/usr/bin/env python3
# gravel_volume_driveway.py
# Source: original (written for this reference collection; not collected from an external project)
# Author: ai-agents-complete-reference contributors
# Licence: MIT
# Source URL: none (original work)
# Usage: python3 gravel_volume_driveway.py --help
# Safety: local only; no network, no deletion, no external commands, no secrets;
#         writes only to an explicit --output path, otherwise prints to stdout.
"""Compute gravel volume and tonnes for a driveway.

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
    vol=a.length_m*a.width_m*a.depth_cm/100
    return f"volume={vol:.3f} m3; weight approx {vol*a.density_t_per_m3:.2f} tonnes"

def main():
    p = argparse.ArgumentParser(description='Compute gravel volume and tonnes for a driveway.')
    p.add_argument("--length-m", type=float, default=10, help='Length m')
    p.add_argument("--width-m", type=float, default=3, help='Width m')
    p.add_argument("--depth-cm", type=float, default=10, help='Depth cm')
    p.add_argument("--density-t-per-m3", type=float, default=1.6, help='Gravel density t/m3')
    p.add_argument("-o", "--output", help="Write result to this path instead of stdout")
    a = p.parse_args()
    emit(a, run(a))

if __name__ == "__main__":
    main()
