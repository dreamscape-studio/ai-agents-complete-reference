#!/usr/bin/env python3
# concrete_volume_slab.py
# Source: original (written for this reference collection; not collected from an external project)
# Author: ai-agents-complete-reference contributors
# Licence: MIT
# Source URL: none (original work)
# Usage: python3 concrete_volume_slab.py --help
# Safety: local only; no network, no deletion, no external commands, no secrets;
#         writes only to an explicit --output path, otherwise prints to stdout.
"""Compute concrete volume and bag count for a slab.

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
    vol=a.length_m*a.width_m*a.thickness_cm/100; bags=math.ceil(vol/max(a.bag_yield_m3,1e-9))
    return f"concrete volume={vol:.3f} m3; bags approx {bags} (plus waste allowance advised)"

def main():
    p = argparse.ArgumentParser(description='Compute concrete volume and bag count for a slab.')
    p.add_argument("--length-m", type=float, default=5, help='Length m')
    p.add_argument("--width-m", type=float, default=4, help='Width m')
    p.add_argument("--thickness-cm", type=float, default=10, help='Thickness cm')
    p.add_argument("--bag-yield-m3", type=float, default=0.015, help='Yield per bag m3')
    p.add_argument("-o", "--output", help="Write result to this path instead of stdout")
    a = p.parse_args()
    emit(a, run(a))

if __name__ == "__main__":
    main()
