#!/usr/bin/env python3
# football_passing_rating_nfl.py
# Source: original (written for this reference collection; not collected from an external project)
# Author: ai-agents-complete-reference contributors
# Licence: MIT
# Source URL: none (original work)
# Usage: python3 football_passing_rating_nfl.py --help
# Safety: local only; no network, no deletion, no external commands, no secrets;
#         writes only to an explicit --output path, otherwise prints to stdout.
"""Compute NFL passer rating.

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
    att=max(a.attempts,1e-9)
    def clamp(x): return min(max(x,0),2.375)
    c=clamp((a.completions/att-0.3)*5); y=clamp((a.yards/att-3)*0.25)
    t=clamp(a.touchdowns/att*20); i=clamp(2.375-a.interceptions/att*25)
    return f"NFL passer rating={(c+y+t+i)/6*100:.2f}"

def main():
    p = argparse.ArgumentParser(description='Compute NFL passer rating.')
    p.add_argument("--completions", type=float, default=25, help='Completions')
    p.add_argument("--attempts", type=float, default=35, help='Attempts')
    p.add_argument("--yards", type=float, default=300, help='Passing yards')
    p.add_argument("--touchdowns", type=float, default=3, help='Touchdowns')
    p.add_argument("--interceptions", type=float, default=1, help='Interceptions')
    p.add_argument("-o", "--output", help="Write result to this path instead of stdout")
    a = p.parse_args()
    emit(a, run(a))

if __name__ == "__main__":
    main()
