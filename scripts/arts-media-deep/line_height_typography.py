#!/usr/bin/env python3
# line_height_typography.py
# Source: original (written for this reference collection; not collected from an external project)
# Author: ai-agents-complete-reference contributors
# Licence: MIT
# Source URL: none (original work)
# Usage: python3 line_height_typography.py --help
# Safety: local only; no network, no deletion, no external commands, no secrets;
#         writes only to an explicit --output path, otherwise prints to stdout.
"""Compute line height and lines fitting a text block.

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
    lh=a.font_px*a.ratio; lines=int(a.block_height_px//max(lh,1e-9))
    return f"line height={lh:.2f} px; full lines fitting={lines}"

def main():
    p = argparse.ArgumentParser(description='Compute line height and lines fitting a text block.')
    p.add_argument("--font-px", type=float, default=16, help='Font size px')
    p.add_argument("--ratio", type=float, default=1.5, help='Line-height ratio')
    p.add_argument("--block-height-px", type=float, default=600, help='Block height px')
    p.add_argument("-o", "--output", help="Write result to this path instead of stdout")
    a = p.parse_args()
    emit(a, run(a))

if __name__ == "__main__":
    main()
