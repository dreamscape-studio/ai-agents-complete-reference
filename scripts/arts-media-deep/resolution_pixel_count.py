#!/usr/bin/env python3
# resolution_pixel_count.py
# Source: original (written for this reference collection; not collected from an external project)
# Author: ai-agents-complete-reference contributors
# Licence: MIT
# Source URL: none (original work)
# Usage: python3 resolution_pixel_count.py --help
# Safety: local only; no network, no deletion, no external commands, no secrets;
#         writes only to an explicit --output path, otherwise prints to stdout.
"""Compare pixel counts of two resolutions.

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
    p1=a.width1*a.height1; p2=a.width2*a.height2
    return f"{a.width1}x{a.height1}={p1/1e6:.2f} MP; {a.width2}x{a.height2}={p2/1e6:.2f} MP; ratio={p1/max(p2,1):.3f}x"

def main():
    p = argparse.ArgumentParser(description='Compare pixel counts of two resolutions.')
    p.add_argument("--width1", type=int, default=3840, help='First width')
    p.add_argument("--height1", type=int, default=2160, help='First height')
    p.add_argument("--width2", type=int, default=1920, help='Second width')
    p.add_argument("--height2", type=int, default=1080, help='Second height')
    p.add_argument("-o", "--output", help="Write result to this path instead of stdout")
    a = p.parse_args()
    emit(a, run(a))

if __name__ == "__main__":
    main()
