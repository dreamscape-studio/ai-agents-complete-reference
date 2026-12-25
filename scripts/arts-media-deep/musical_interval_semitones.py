#!/usr/bin/env python3
# musical_interval_semitones.py
# Source: original (written for this reference collection; not collected from an external project)
# Author: ai-agents-complete-reference contributors
# Licence: MIT
# Source URL: none (original work)
# Usage: python3 musical_interval_semitones.py --help
# Safety: local only; no network, no deletion, no external commands, no secrets;
#         writes only to an explicit --output path, otherwise prints to stdout.
"""Compute frequency ratio for a musical interval in semitones.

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
    ratio=2**(a.semitones/12)
    return f"{a.semitones:g} semitones: ratio={ratio:.5f}; {a.base_hz:g} Hz -> {a.base_hz*ratio:.2f} Hz"

def main():
    p = argparse.ArgumentParser(description='Compute frequency ratio for a musical interval in semitones.')
    p.add_argument("--semitones", type=float, default=7, help='Interval in semitones')
    p.add_argument("--base-hz", type=float, default=440, help='Base frequency Hz')
    p.add_argument("-o", "--output", help="Write result to this path instead of stdout")
    a = p.parse_args()
    emit(a, run(a))

if __name__ == "__main__":
    main()
