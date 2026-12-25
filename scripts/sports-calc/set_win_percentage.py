#!/usr/bin/env python3
# set_win_percentage.py
# Source: original (written for this reference collection; not collected from an external project)
# Author: ai-agents-complete-reference contributors
# Licence: MIT
# Source URL: none (original work)
# Usage: python3 set_win_percentage.py --help
# Safety: local only; no network, no deletion, no external commands, no secrets;
#         writes only to an explicit --output path, otherwise prints to stdout.
"""Compute match/set win percentages for racket sports.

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
    return f"match win={100*a.matches_won/max(a.matches_played,1):.1f}%; set win={100*a.sets_won/max(a.sets_played,1):.1f}%"

def main():
    p = argparse.ArgumentParser(description='Compute match/set win percentages for racket sports.')
    p.add_argument("--matches-won", type=int, default=18, help='Matches won')
    p.add_argument("--matches-played", type=int, default=25, help='Matches played')
    p.add_argument("--sets-won", type=int, default=45, help='Sets won')
    p.add_argument("--sets-played", type=int, default=68, help='Sets played')
    p.add_argument("-o", "--output", help="Write result to this path instead of stdout")
    a = p.parse_args()
    emit(a, run(a))

if __name__ == "__main__":
    main()
