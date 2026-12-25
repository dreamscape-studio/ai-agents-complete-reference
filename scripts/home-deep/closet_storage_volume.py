#!/usr/bin/env python3
# closet_storage_volume.py
# Source: original (written for this reference collection; not collected from an external project)
# Author: ai-agents-complete-reference contributors
# Licence: MIT
# Source URL: none (original work)
# Usage: python3 closet_storage_volume.py --help
# Safety: local only; no network, no deletion, no external commands, no secrets;
#         writes only to an explicit --output path, otherwise prints to stdout.
"""Compute closet volume and hanging-rail capacity estimate.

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
    vol=a.width_m*a.depth_m*a.height_m
    return f"volume={vol:.3f} m3; hanging rail={a.width_m:.2f} m (approx {int(a.width_m*100/3)} garments at 3 cm each)"

def main():
    p = argparse.ArgumentParser(description='Compute closet volume and hanging-rail capacity estimate.')
    p.add_argument("--width-m", type=float, default=2, help='Width m')
    p.add_argument("--depth-m", type=float, default=0.6, help='Depth m')
    p.add_argument("--height-m", type=float, default=2.4, help='Height m')
    p.add_argument("-o", "--output", help="Write result to this path instead of stdout")
    a = p.parse_args()
    emit(a, run(a))

if __name__ == "__main__":
    main()
