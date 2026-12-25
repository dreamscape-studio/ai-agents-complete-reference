#!/usr/bin/env python3
# cricket_run_rate.py
# Source: original (written for this reference collection; not collected from an external project)
# Author: ai-agents-complete-reference contributors
# Licence: MIT
# Source URL: none (original work)
# Usage: python3 cricket_run_rate.py --help
# Safety: local only; no network, no deletion, no external commands, no secrets;
#         writes only to an explicit --output path, otherwise prints to stdout.
"""Compute cricket run rate and required run rate.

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
    rr=a.runs/max(a.overs,1e-9); req=max(a.target-a.runs,0)/max(a.overs_remaining,1e-9)
    return f"current run rate={rr:.2f}/over; required={req:.2f}/over"

def main():
    p = argparse.ArgumentParser(description='Compute cricket run rate and required run rate.')
    p.add_argument("--runs", type=int, default=240, help='Runs scored')
    p.add_argument("--overs", type=float, default=40, help='Overs faced')
    p.add_argument("--target", type=int, default=281, help='Target runs')
    p.add_argument("--overs-remaining", type=float, default=10, help='Overs remaining')
    p.add_argument("-o", "--output", help="Write result to this path instead of stdout")
    a = p.parse_args()
    emit(a, run(a))

if __name__ == "__main__":
    main()
