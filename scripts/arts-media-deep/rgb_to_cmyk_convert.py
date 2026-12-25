#!/usr/bin/env python3
# rgb_to_cmyk_convert.py
# Source: original (written for this reference collection; not collected from an external project)
# Author: ai-agents-complete-reference contributors
# Licence: MIT
# Source URL: none (original work)
# Usage: python3 rgb_to_cmyk_convert.py --help
# Safety: local only; no network, no deletion, no external commands, no secrets;
#         writes only to an explicit --output path, otherwise prints to stdout.
"""Convert RGB values to CMYK percentages.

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
    r,g,b=[min(max(x,0),255)/255 for x in (a.red,a.green,a.blue)]; k=1-max(r,g,b)
    if k>=1: c=m=y=0.0
    else: c=(1-r-k)/(1-k); m=(1-g-k)/(1-k); y=(1-b-k)/(1-k)
    return f"CMYK=({c*100:.1f}%, {m*100:.1f}%, {y*100:.1f}%, {k*100:.1f}%)"

def main():
    p = argparse.ArgumentParser(description='Convert RGB values to CMYK percentages.')
    p.add_argument("--red", type=int, default=51, help='Red 0-255')
    p.add_argument("--green", type=int, default=102, help='Green 0-255')
    p.add_argument("--blue", type=int, default=153, help='Blue 0-255')
    p.add_argument("-o", "--output", help="Write result to this path instead of stdout")
    a = p.parse_args()
    emit(a, run(a))

if __name__ == "__main__":
    main()
