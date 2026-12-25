#!/usr/bin/env python3
# focal_length_crop_factor.py
# Source: original (written for this reference collection; not collected from an external project)
# Author: ai-agents-complete-reference contributors
# Licence: MIT
# Source URL: none (original work)
# Usage: python3 focal_length_crop_factor.py --help
# Safety: local only; no network, no deletion, no external commands, no secrets;
#         writes only to an explicit --output path, otherwise prints to stdout.
"""Compute full-frame equivalent focal length with crop factor.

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
    eq=a.focal_mm*a.crop_factor
    return f"{a.focal_mm:g} mm x {a.crop_factor:g} crop = {eq:.1f} mm full-frame equivalent"

def main():
    p = argparse.ArgumentParser(description='Compute full-frame equivalent focal length with crop factor.')
    p.add_argument("--focal-mm", type=float, default=35, help='Lens focal length mm')
    p.add_argument("--crop-factor", type=float, default=1.5, help='Sensor crop factor')
    p.add_argument("-o", "--output", help="Write result to this path instead of stdout")
    a = p.parse_args()
    emit(a, run(a))

if __name__ == "__main__":
    main()
