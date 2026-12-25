#!/usr/bin/env python3
# deck_boards_needed.py
# Source: original (written for this reference collection; not collected from an external project)
# Author: ai-agents-complete-reference contributors
# Licence: MIT
# Source URL: none (original work)
# Usage: python3 deck_boards_needed.py --help
# Safety: local only; no network, no deletion, no external commands, no secrets;
#         writes only to an explicit --output path, otherwise prints to stdout.
"""Estimate deck boards including spacing and waste.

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
    pitch=(a.board_width_mm+a.gap_mm)/1000; boards=math.ceil(a.deck_width_m/max(pitch,1e-9)*(1+a.waste_percent/100))
    return f"boards approx {boards} of {a.deck_length_m:g} m (before cutting optimisation)"

def main():
    p = argparse.ArgumentParser(description='Estimate deck boards including spacing and waste.')
    p.add_argument("--deck-width-m", type=float, default=4, help='Deck width m')
    p.add_argument("--deck-length-m", type=float, default=5, help='Deck length (board direction) m')
    p.add_argument("--board-width-mm", type=float, default=140, help='Board width mm')
    p.add_argument("--gap-mm", type=float, default=5, help='Gap mm')
    p.add_argument("--waste-percent", type=float, default=10, help='Waste percent')
    p.add_argument("-o", "--output", help="Write result to this path instead of stdout")
    a = p.parse_args()
    emit(a, run(a))

if __name__ == "__main__":
    main()
