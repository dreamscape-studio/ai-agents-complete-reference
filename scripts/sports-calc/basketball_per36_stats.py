#!/usr/bin/env python3
# basketball_per36_stats.py
# Source: original (written for this reference collection; not collected from an external project)
# Author: ai-agents-complete-reference contributors
# Licence: MIT
# Source URL: none (original work)
# Usage: python3 basketball_per36_stats.py --help
# Safety: local only; no network, no deletion, no external commands, no secrets;
#         writes only to an explicit --output path, otherwise prints to stdout.
"""Scale basketball counting stats to per-36 minutes.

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
    k=36/max(a.minutes,1e-9)
    return f"per 36 min: {a.points*k:.1f} pts, {a.rebounds*k:.1f} reb, {a.assists*k:.1f} ast"

def main():
    p = argparse.ArgumentParser(description='Scale basketball counting stats to per-36 minutes.')
    p.add_argument("--points", type=float, default=18, help='Points')
    p.add_argument("--rebounds", type=float, default=7, help='Rebounds')
    p.add_argument("--assists", type=float, default=5, help='Assists')
    p.add_argument("--minutes", type=float, default=24, help='Minutes played')
    p.add_argument("-o", "--output", help="Write result to this path instead of stdout")
    a = p.parse_args()
    emit(a, run(a))

if __name__ == "__main__":
    main()
