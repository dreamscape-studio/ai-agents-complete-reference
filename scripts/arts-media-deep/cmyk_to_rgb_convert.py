#!/usr/bin/env python3
# cmyk_to_rgb_convert.py
# Source: original (written for this reference collection; not collected from an external project)
# Author: ai-agents-complete-reference contributors
# Licence: MIT
# Source URL: none (original work)
# Usage: python3 cmyk_to_rgb_convert.py --help
# Safety: local only; no network, no deletion, no external commands, no secrets;
#         writes only to an explicit --output path, otherwise prints to stdout.
"""Convert CMYK percentages to RGB values.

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
    c,m,y,k=[min(max(x,0),100)/100 for x in (a.cyan,a.magenta,a.yellow,a.black)]
    r=round(255*(1-c)*(1-k)); g=round(255*(1-m)*(1-k)); b=round(255*(1-y)*(1-k))
    return f"RGB=({r},{g},{b}) hex=#{r:02X}{g:02X}{b:02X}"

def main():
    p = argparse.ArgumentParser(description='Convert CMYK percentages to RGB values.')
    p.add_argument("--cyan", type=float, default=67, help='Cyan percent')
    p.add_argument("--magenta", type=float, default=33, help='Magenta percent')
    p.add_argument("--yellow", type=float, default=0, help='Yellow percent')
    p.add_argument("--black", type=float, default=40, help='Black percent')
    p.add_argument("-o", "--output", help="Write result to this path instead of stdout")
    a = p.parse_args()
    emit(a, run(a))

if __name__ == "__main__":
    main()
