#!/usr/bin/env python3
# lumber_board_feet.py
# Source: original (written for this reference collection; not collected from an external project)
# Author: ai-agents-complete-reference contributors
# Licence: MIT
# Source URL: none (original work)
# Usage: python3 lumber_board_feet.py --help
# Safety: local only; no network, no deletion, no external commands, no secrets;
#         writes only to an explicit --output path, otherwise prints to stdout.
"""Compute lumber board feet and cost.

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
    bf=a.thickness_in*a.width_in*a.length_ft/12*a.pieces
    return f"board feet={bf:.2f}; cost approx {bf*a.price_per_board_foot:.2f}"

def main():
    p = argparse.ArgumentParser(description='Compute lumber board feet and cost.')
    p.add_argument("--thickness-in", type=float, default=2, help='Thickness inches')
    p.add_argument("--width-in", type=float, default=6, help='Width inches')
    p.add_argument("--length-ft", type=float, default=8, help='Length feet')
    p.add_argument("--pieces", type=int, default=10, help='Pieces')
    p.add_argument("--price-per-board-foot", type=float, default=4, help='Price per board foot')
    p.add_argument("-o", "--output", help="Write result to this path instead of stdout")
    a = p.parse_args()
    emit(a, run(a))

if __name__ == "__main__":
    main()
