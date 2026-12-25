#!/usr/bin/env python3
# hex_color_luminance_deep.py
# Source: original (written for this reference collection; not collected from an external project)
# Author: ai-agents-complete-reference contributors
# Licence: MIT
# Source URL: none (original work)
# Usage: python3 hex_color_luminance_deep.py --help
# Safety: local only; no network, no deletion, no external commands, no secrets;
#         writes only to an explicit --output path, otherwise prints to stdout.
"""Compute relative luminance of an RGB colour (WCAG formula).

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
    def lin(c):
        c=min(max(c,0),255)/255
        return c/12.92 if c<=0.03928 else ((c+0.055)/1.055)**2.4
    lum=0.2126*lin(a.red)+0.7152*lin(a.green)+0.0722*lin(a.blue)
    return f"RGB({a.red},{a.green},{a.blue}) relative luminance={lum:.5f}"

def main():
    p = argparse.ArgumentParser(description='Compute relative luminance of an RGB colour (WCAG formula).')
    p.add_argument("--red", type=int, default=51, help='Red 0-255')
    p.add_argument("--green", type=int, default=102, help='Green 0-255')
    p.add_argument("--blue", type=int, default=153, help='Blue 0-255')
    p.add_argument("-o", "--output", help="Write result to this path instead of stdout")
    a = p.parse_args()
    emit(a, run(a))

if __name__ == "__main__":
    main()
