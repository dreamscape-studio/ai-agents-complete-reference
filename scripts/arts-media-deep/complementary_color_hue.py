#!/usr/bin/env python3
# complementary_color_hue.py
# Source: original (written for this reference collection; not collected from an external project)
# Author: ai-agents-complete-reference contributors
# Licence: MIT
# Source URL: none (original work)
# Usage: python3 complementary_color_hue.py --help
# Safety: local only; no network, no deletion, no external commands, no secrets;
#         writes only to an explicit --output path, otherwise prints to stdout.
"""Find complementary, analogous and triadic hues.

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
    h=a.hue%360
    return f"hue={h:g}; complementary={(h+180)%360:g}; analogous={(h-30)%360:g}/{(h+30)%360:g}; triadic={(h+120)%360:g}/{(h+240)%360:g}"

def main():
    p = argparse.ArgumentParser(description='Find complementary, analogous and triadic hues.')
    p.add_argument("--hue", type=float, default=210, help='Hue degrees 0-360')
    p.add_argument("-o", "--output", help="Write result to this path instead of stdout")
    a = p.parse_args()
    emit(a, run(a))

if __name__ == "__main__":
    main()
