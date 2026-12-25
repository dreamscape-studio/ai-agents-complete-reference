#!/usr/bin/env python3
# max_heart_rate_age.py
# Source: original (written for this reference collection; not collected from an external project)
# Author: ai-agents-complete-reference contributors
# Licence: MIT
# Source URL: none (original work)
# Usage: python3 max_heart_rate_age.py --help
# Safety: local only; no network, no deletion, no external commands, no secrets;
#         writes only to an explicit --output path, otherwise prints to stdout.
"""Estimate max heart rate by age (Tanaka and 220-age).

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
    tanaka=208-0.7*a.age; classic=220-a.age
    return f"Tanaka max HR={tanaka:.1f} bpm; 220-age={classic:.1f} bpm"

def main():
    p = argparse.ArgumentParser(description='Estimate max heart rate by age (Tanaka and 220-age).')
    p.add_argument("--age", type=float, default=30, help='Age years')
    p.add_argument("-o", "--output", help="Write result to this path instead of stdout")
    a = p.parse_args()
    emit(a, run(a))

if __name__ == "__main__":
    main()
