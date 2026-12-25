#!/usr/bin/env python3
# stair_riser_tread_calc.py
# Source: original (written for this reference collection; not collected from an external project)
# Author: ai-agents-complete-reference contributors
# Licence: MIT
# Source URL: none (original work)
# Usage: python3 stair_riser_tread_calc.py --help
# Safety: local only; no network, no deletion, no external commands, no secrets;
#         writes only to an explicit --output path, otherwise prints to stdout.
"""Compute stair riser height and tread count for a floor height.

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
    risers=max(1,round(a.floor_height_cm/max(a.target_riser_cm,1e-9)))
    actual=a.floor_height_cm/risers; run=(risers-1)*a.tread_cm
    return f"risers={risers}; actual riser={actual:.2f} cm; treads={risers-1}; total run={run:.0f} cm; 2R+T={2*actual+a.tread_cm:.1f} cm"

def main():
    p = argparse.ArgumentParser(description='Compute stair riser height and tread count for a floor height.')
    p.add_argument("--floor-height-cm", type=float, default=280, help='Floor-to-floor height cm')
    p.add_argument("--target-riser-cm", type=float, default=17.5, help='Target riser cm')
    p.add_argument("--tread-cm", type=float, default=25, help='Tread depth cm')
    p.add_argument("-o", "--output", help="Write result to this path instead of stdout")
    a = p.parse_args()
    emit(a, run(a))

if __name__ == "__main__":
    main()
