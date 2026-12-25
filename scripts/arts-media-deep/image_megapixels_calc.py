#!/usr/bin/env python3
# image_megapixels_calc.py
# Source: original (written for this reference collection; not collected from an external project)
# Author: ai-agents-complete-reference contributors
# Licence: MIT
# Source URL: none (original work)
# Usage: python3 image_megapixels_calc.py --help
# Safety: local only; no network, no deletion, no external commands, no secrets;
#         writes only to an explicit --output path, otherwise prints to stdout.
"""Compute megapixels and uncompressed size of an image.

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
    px=a.width*a.height
    return f"{a.width}x{a.height} = {px/1e6:.2f} MP; raw size={px*a.bytes_per_pixel/1e6:.2f} MB"

def main():
    p = argparse.ArgumentParser(description='Compute megapixels and uncompressed size of an image.')
    p.add_argument("--width", type=int, default=6000, help='Width pixels')
    p.add_argument("--height", type=int, default=4000, help='Height pixels')
    p.add_argument("--bytes-per-pixel", type=int, default=3, help='Bytes per pixel')
    p.add_argument("-o", "--output", help="Write result to this path instead of stdout")
    a = p.parse_args()
    emit(a, run(a))

if __name__ == "__main__":
    main()
