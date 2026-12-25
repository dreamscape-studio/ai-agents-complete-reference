#!/usr/bin/env python3
# progressive_overload_next_weight.py
# Source: original (written for this reference collection; not collected from an external project)
# Author: ai-agents-complete-reference contributors
# Licence: MIT
# Source URL: none (original work)
# Usage: python3 progressive_overload_next_weight.py --help
# Safety: local only; no network, no deletion, no external commands, no secrets;
#         writes only to an explicit --output path, otherwise prints to stdout.
"""Suggest next weight after hitting a rep target.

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
    if a.reps_done>=a.rep_target: nxt=a.weight_kg+a.increment_kg; note="target hit, add weight"
    else: nxt=a.weight_kg; note="target missed, repeat weight"
    return f"next weight={nxt:.1f} kg ({note})"

def main():
    p = argparse.ArgumentParser(description='Suggest next weight after hitting a rep target.')
    p.add_argument("--weight-kg", type=float, default=60, help='Current weight kg')
    p.add_argument("--reps-done", type=int, default=12, help='Reps completed')
    p.add_argument("--rep-target", type=int, default=10, help='Rep target')
    p.add_argument("--increment-kg", type=float, default=2.5, help='Increment kg')
    p.add_argument("-o", "--output", help="Write result to this path instead of stdout")
    a = p.parse_args()
    emit(a, run(a))

if __name__ == "__main__":
    main()
