#!/usr/bin/env python3
# race_age_grade_percent.py
# Source: original (written for this reference collection; not collected from an external project)
# Author: ai-agents-complete-reference contributors
# Licence: MIT
# Source URL: none (original work)
# Usage: python3 race_age_grade_percent.py --help
# Safety: local only; no network, no deletion, no external commands, no secrets;
#         writes only to an explicit --output path, otherwise prints to stdout.
"""Rough age-grade percentage versus an open standard.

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
    graded=a.open_standard_seconds/max(a.age_factor,1e-9); pct=100*graded/max(a.your_seconds,1e-9)
    return f"age-graded standard={graded:.1f} s; age grade approx {pct:.2f}% (factor supplied by user)"

def main():
    p = argparse.ArgumentParser(description='Rough age-grade percentage versus an open standard.')
    p.add_argument("--your-seconds", type=float, default=2400, help='Your time seconds')
    p.add_argument("--open-standard-seconds", type=float, default=1800, help='Open standard seconds')
    p.add_argument("--age-factor", type=float, default=0.92, help='Age factor 0-1 (tables vary)')
    p.add_argument("-o", "--output", help="Write result to this path instead of stdout")
    a = p.parse_args()
    emit(a, run(a))

if __name__ == "__main__":
    main()
