#!/usr/bin/env python3
# font_size_pt_to_px.py
# Source: original (written for this reference collection; not collected from an external project)
# Author: ai-agents-complete-reference contributors
# Licence: MIT
# Source URL: none (original work)
# Usage: python3 font_size_pt_to_px.py --help
# Safety: local only; no network, no deletion, no external commands, no secrets;
#         writes only to an explicit --output path, otherwise prints to stdout.
"""Convert font size between points, pixels and rem.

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
    px=a.points*a.dpi/72
    return f"{a.points:g} pt = {px:.2f} px at {a.dpi:g} dpi = {px/max(a.root_px,1e-9):.4f} rem"

def main():
    p = argparse.ArgumentParser(description='Convert font size between points, pixels and rem.')
    p.add_argument("--points", type=float, default=12, help='Size in points')
    p.add_argument("--dpi", type=float, default=96, help='Screen DPI')
    p.add_argument("--root-px", type=float, default=16, help='Root font px for rem')
    p.add_argument("-o", "--output", help="Write result to this path instead of stdout")
    a = p.parse_args()
    emit(a, run(a))

if __name__ == "__main__":
    main()
