#!/usr/bin/env python3
# color_palette_tints_shades.py
# Source: original (written for this reference collection; not collected from an external project)
# Author: ai-agents-complete-reference contributors
# Licence: MIT
# Source URL: none (original work)
# Usage: python3 color_palette_tints_shades.py --help
# Safety: local only; no network, no deletion, no external commands, no secrets;
#         writes only to an explicit --output path, otherwise prints to stdout.
"""Generate tints and shades of an RGB colour by percentage steps.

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
    lines=[]
    for i in range(1,a.steps+1):
        t=i/(a.steps+1)
        tint=tuple(round(c+(255-c)*t) for c in (a.red,a.green,a.blue))
        shade=tuple(round(c*(1-t)) for c in (a.red,a.green,a.blue))
        lines.append(f"step {i}: tint #{tint[0]:02X}{tint[1]:02X}{tint[2]:02X}  shade #{shade[0]:02X}{shade[1]:02X}{shade[2]:02X}")
    return "\n".join(lines)

def main():
    p = argparse.ArgumentParser(description='Generate tints and shades of an RGB colour by percentage steps.')
    p.add_argument("--red", type=int, default=51, help='Red 0-255')
    p.add_argument("--green", type=int, default=102, help='Green 0-255')
    p.add_argument("--blue", type=int, default=153, help='Blue 0-255')
    p.add_argument("--steps", type=int, default=4, help='Steps each way')
    p.add_argument("-o", "--output", help="Write result to this path instead of stdout")
    a = p.parse_args()
    emit(a, run(a))

if __name__ == "__main__":
    main()
