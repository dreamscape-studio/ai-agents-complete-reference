#!/usr/bin/env python3
# dpi_print_dimensions.py
# Source: original (written for this reference collection; not collected from an external project)
# Author: ai-agents-complete-reference contributors
# Licence: MIT
# Source URL: none (original work)
# Usage: python3 dpi_print_dimensions.py --help
# Safety: local only; no network, no deletion, no external commands, no secrets;
#         writes only to an explicit --output path, otherwise prints to stdout.
"""Compute print dimensions at a given DPI.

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
    w=a.width_px/max(a.dpi,1e-9); h=a.height_px/max(a.dpi,1e-9)
    return f"print size={w:.2f} x {h:.2f} in = {w*2.54:.2f} x {h*2.54:.2f} cm at {a.dpi:g} DPI"

def main():
    p = argparse.ArgumentParser(description='Compute print dimensions at a given DPI.')
    p.add_argument("--width-px", type=int, default=3000, help='Width pixels')
    p.add_argument("--height-px", type=int, default=2000, help='Height pixels')
    p.add_argument("--dpi", type=float, default=300, help='Dots per inch')
    p.add_argument("-o", "--output", help="Write result to this path instead of stdout")
    a = p.parse_args()
    emit(a, run(a))

if __name__ == "__main__":
    main()
