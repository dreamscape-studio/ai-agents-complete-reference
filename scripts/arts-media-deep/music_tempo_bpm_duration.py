#!/usr/bin/env python3
# music_tempo_bpm_duration.py
# Source: original (written for this reference collection; not collected from an external project)
# Author: ai-agents-complete-reference contributors
# Licence: MIT
# Source URL: none (original work)
# Usage: python3 music_tempo_bpm_duration.py --help
# Safety: local only; no network, no deletion, no external commands, no secrets;
#         writes only to an explicit --output path, otherwise prints to stdout.
"""Compute bar and beat duration from tempo.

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
    beat=60/max(a.bpm,1e-9); total=beat*a.beats_per_bar*a.bars
    return f"beat={beat:.3f} s; bar={beat*a.beats_per_bar:.3f} s; {a.bars} bars={total:.2f} s"

def main():
    p = argparse.ArgumentParser(description='Compute bar and beat duration from tempo.')
    p.add_argument("--bpm", type=float, default=120, help='Beats per minute')
    p.add_argument("--beats-per-bar", type=int, default=4, help='Beats per bar')
    p.add_argument("--bars", type=int, default=16, help='Number of bars')
    p.add_argument("-o", "--output", help="Write result to this path instead of stdout")
    a = p.parse_args()
    emit(a, run(a))

if __name__ == "__main__":
    main()
