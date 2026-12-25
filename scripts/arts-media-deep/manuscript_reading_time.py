#!/usr/bin/env python3
# manuscript_reading_time.py
# Source: original (written for this reference collection; not collected from an external project)
# Author: ai-agents-complete-reference contributors
# Licence: MIT
# Source URL: none (original work)
# Usage: python3 manuscript_reading_time.py --help
# Safety: local only; no network, no deletion, no external commands, no secrets;
#         writes only to an explicit --output path, otherwise prints to stdout.
"""Estimate manuscript reading/aloud time and audiobook length.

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
    mins=a.words/max(a.narration_wpm,1e-9)
    return f"audiobook length approx {mins/60:.2f} h ({mins:.0f} min) at {a.narration_wpm:g} wpm"

def main():
    p = argparse.ArgumentParser(description='Estimate manuscript reading/aloud time and audiobook length.')
    p.add_argument("--words", type=int, default=90000, help='Word count')
    p.add_argument("--narration-wpm", type=float, default=150, help='Narration words per minute')
    p.add_argument("-o", "--output", help="Write result to this path instead of stdout")
    a = p.parse_args()
    emit(a, run(a))

if __name__ == "__main__":
    main()
