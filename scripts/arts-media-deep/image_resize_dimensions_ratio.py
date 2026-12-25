#!/usr/bin/env python3
# image_resize_dimensions_ratio.py
# Source: original (written for this reference collection; not collected from an external project)
# Author: ai-agents-complete-reference contributors
# Licence: MIT
# Source URL: none (original work)
# Usage: python3 image_resize_dimensions_ratio.py --help
# Safety: local only; no network, no deletion, no external commands, no secrets;
#         writes only to an explicit --output path, otherwise prints to stdout.
"""Resize image dimensions to a target width keeping ratio.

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
    scale=a.target_width/max(a.width,1); th=round(a.height*scale)
    return f"{a.width}x{a.height} -> {a.target_width}x{th} (scale {scale:.4f})"

def main():
    p = argparse.ArgumentParser(description='Resize image dimensions to a target width keeping ratio.')
    p.add_argument("--width", type=int, default=6000, help='Original width')
    p.add_argument("--height", type=int, default=4000, help='Original height')
    p.add_argument("--target-width", type=int, default=1200, help='Target width')
    p.add_argument("-o", "--output", help="Write result to this path instead of stdout")
    a = p.parse_args()
    emit(a, run(a))

if __name__ == "__main__":
    main()
