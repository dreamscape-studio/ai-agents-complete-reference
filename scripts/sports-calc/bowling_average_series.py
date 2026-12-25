#!/usr/bin/env python3
# bowling_average_series.py
# Source: original (written for this reference collection; not collected from an external project)
# Author: ai-agents-complete-reference contributors
# Licence: MIT
# Source URL: none (original work)
# Usage: python3 bowling_average_series.py --help
# Safety: local only; no network, no deletion, no external commands, no secrets;
#         writes only to an explicit --output path, otherwise prints to stdout.
"""Compute bowling series average and handicap.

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
    avg=(a.game1+a.game2+a.game3)/3; hcp=max(0,(a.basis-avg)*a.percent/100)
    return f"series={a.game1+a.game2+a.game3}; average={avg:.2f}; handicap/game={hcp:.1f}"

def main():
    p = argparse.ArgumentParser(description='Compute bowling series average and handicap.')
    p.add_argument("--game1", type=int, default=180, help='Game 1 score')
    p.add_argument("--game2", type=int, default=195, help='Game 2 score')
    p.add_argument("--game3", type=int, default=165, help='Game 3 score')
    p.add_argument("--basis", type=int, default=220, help='Handicap basis score')
    p.add_argument("--percent", type=float, default=90, help='Handicap percent')
    p.add_argument("-o", "--output", help="Write result to this path instead of stdout")
    a = p.parse_args()
    emit(a, run(a))

if __name__ == "__main__":
    main()
