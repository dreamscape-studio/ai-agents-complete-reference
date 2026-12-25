#!/usr/bin/env python3
# color_rgb_to_hex.py
# Source: original (written for this reference collection; not collected from an external project)
# Author: ai-agents-complete-reference contributors
# Licence: MIT
# Source URL: none (original work)
# Usage: python3 color_rgb_to_hex.py --help
# Safety: local only; no network, no deletion, no external commands, no secrets;
#         writes only to an explicit --output path, otherwise prints to stdout.
"""Convert RGB components (0-255) to a hex colour.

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
    vals = (a.red, a.green, a.blue)
    if any(not 0 <= v <= 255 for v in vals):
        raise SystemExit("error: components must be 0-255")
    return "#%02x%02x%02x" % vals

def main():
    p = argparse.ArgumentParser(description='Convert RGB components (0-255) to a hex colour.')
    p.add_argument("red", type=int, help="Red 0-255")
    p.add_argument("green", type=int, help="Green 0-255")
    p.add_argument("blue", type=int, help="Blue 0-255")
    p.add_argument("-o", "--output", help="Write result to this path instead of stdout")
    a = p.parse_args()
    emit(a, run(a))

if __name__ == "__main__":
    main()
