#!/usr/bin/env python3
# mulch_bags_garden_bed.py
# Source: original (written for this reference collection; not collected from an external project)
# Author: ai-agents-complete-reference contributors
# Licence: MIT
# Source URL: none (original work)
# Usage: python3 mulch_bags_garden_bed.py --help
# Safety: local only; no network, no deletion, no external commands, no secrets;
#         writes only to an explicit --output path, otherwise prints to stdout.
"""Estimate mulch bags for garden beds.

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
    litres=a.area_m2*a.depth_cm/100*1000; bags=math.ceil(litres/max(a.bag_litres,1e-9))
    return f"mulch needed={litres:.0f} L; bags={bags} x {a.bag_litres:g} L"

def main():
    p = argparse.ArgumentParser(description='Estimate mulch bags for garden beds.')
    p.add_argument("--area-m2", type=float, default=20, help='Bed area m2')
    p.add_argument("--depth-cm", type=float, default=7.5, help='Mulch depth cm')
    p.add_argument("--bag-litres", type=float, default=50, help='Bag volume litres')
    p.add_argument("-o", "--output", help="Write result to this path instead of stdout")
    a = p.parse_args()
    emit(a, run(a))

if __name__ == "__main__":
    main()
