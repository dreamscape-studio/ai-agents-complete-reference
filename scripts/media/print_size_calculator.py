#!/usr/bin/env python3
# print_size_calculator.py
# Source: original (written for this reference collection; not collected from an external project)
# Author: ai-agents-complete-reference contributors
# Licence: MIT
# Source URL: none (original work)
# Usage: python3 print_size_calculator.py --help
# Safety: local only; no network, no deletion, no external commands, no secrets;
#         writes only to an explicit --output path, otherwise prints to stdout.
"""Print size in cm/inches for pixel dimensions at a DPI.

Safety: reads local input only, makes no network calls, runs no external
commands, asks for no secrets, and writes only when --output is given.
"""
import argparse, sys
from pathlib import Path


def emit(args, out):
    if not out.endswith("\n"):
        out += "\n"
    if getattr(args, "output", None):
        Path(args.output).write_text(out, encoding="utf-8")
    else:
        sys.stdout.write(out)

def run(a):
    if a.dpi <= 0:
        raise SystemExit("error: --dpi must be positive")
    wi, hi = a.width / a.dpi, a.height / a.dpi
    return ("at %.0f dpi: %.2f x %.2f inches = %.1f x %.1f cm"
            % (a.dpi, wi, hi, wi * 2.54, hi * 2.54))

def main():
    p = argparse.ArgumentParser(description='Print size in cm/inches for pixel dimensions at a DPI.')
    p.add_argument("width", type=int, help="Width in pixels")
    p.add_argument("height", type=int, help="Height in pixels")
    p.add_argument("--dpi", type=float, default=300, help="Dots per inch (default 300)")
    p.add_argument("-o", "--output", help="Write result to this path instead of stdout")
    a = p.parse_args()
    emit(a, run(a))

if __name__ == "__main__":
    main()
