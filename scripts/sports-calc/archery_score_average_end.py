#!/usr/bin/env python3
# archery_score_average_end.py
# Source: original (written for this reference collection; not collected from an external project)
# Author: ai-agents-complete-reference contributors
# Licence: MIT
# Source URL: none (original work)
# Usage: python3 archery_score_average_end.py --help
# Safety: local only; no network, no deletion, no external commands, no secrets;
#         writes only to an explicit --output path, otherwise prints to stdout.
"""Analyse archery scoring per end and per arrow.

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
    avg=a.total_score/max(a.arrows,1); pct=100*a.total_score/max(a.arrows*a.max_per_arrow,1)
    return f"average arrow={avg:.2f}; per 6-arrow end={avg*6:.1f}; {pct:.1f}% of maximum"

def main():
    p = argparse.ArgumentParser(description='Analyse archery scoring per end and per arrow.')
    p.add_argument("--total-score", type=int, default=540, help='Total score')
    p.add_argument("--arrows", type=int, default=72, help='Arrows shot')
    p.add_argument("--max-per-arrow", type=int, default=10, help='Max score per arrow')
    p.add_argument("-o", "--output", help="Write result to this path instead of stdout")
    a = p.parse_args()
    emit(a, run(a))

if __name__ == "__main__":
    main()
