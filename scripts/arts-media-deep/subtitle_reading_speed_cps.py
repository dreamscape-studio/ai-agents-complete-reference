#!/usr/bin/env python3
# subtitle_reading_speed_cps.py
# Source: original (written for this reference collection; not collected from an external project)
# Author: ai-agents-complete-reference contributors
# Licence: MIT
# Source URL: none (original work)
# Usage: python3 subtitle_reading_speed_cps.py --help
# Safety: local only; no network, no deletion, no external commands, no secrets;
#         writes only to an explicit --output path, otherwise prints to stdout.
"""Compute subtitle reading speed in characters per second.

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
    cps=a.characters/max(a.seconds,1e-9)
    verdict="comfortable" if cps<=17 else ("fast" if cps<=21 else "too fast for most viewers")
    return f"{cps:.2f} chars/s -> {verdict}"

def main():
    p = argparse.ArgumentParser(description='Compute subtitle reading speed in characters per second.')
    p.add_argument("--characters", type=int, default=84, help='Characters in cue')
    p.add_argument("--seconds", type=float, default=3.5, help='Cue duration seconds')
    p.add_argument("-o", "--output", help="Write result to this path instead of stdout")
    a = p.parse_args()
    emit(a, run(a))

if __name__ == "__main__":
    main()
