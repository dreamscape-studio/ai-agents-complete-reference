#!/usr/bin/env python3
# note_frequency_a440.py
# Source: original (written for this reference collection; not collected from an external project)
# Author: ai-agents-complete-reference contributors
# Licence: MIT
# Source URL: none (original work)
# Usage: python3 note_frequency_a440.py --help
# Safety: local only; no network, no deletion, no external commands, no secrets;
#         writes only to an explicit --output path, otherwise prints to stdout.
"""Compute note frequency from semitones away from A4 (440 Hz).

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
    f=440*2**(a.semitones_from_a4/12)
    return f"frequency={f:.3f} Hz ({a.semitones_from_a4:g} semitones from A4)"

def main():
    p = argparse.ArgumentParser(description='Compute note frequency from semitones away from A4 (440 Hz).')
    p.add_argument("--semitones-from-a4", type=float, default=-9, help='Semitones from A4 (C4=-9)')
    p.add_argument("-o", "--output", help="Write result to this path instead of stdout")
    a = p.parse_args()
    emit(a, run(a))

if __name__ == "__main__":
    main()
