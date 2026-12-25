#!/usr/bin/env python3
# storyboard_shots_runtime.py
# Source: original (written for this reference collection; not collected from an external project)
# Author: ai-agents-complete-reference contributors
# Licence: MIT
# Source URL: none (original work)
# Usage: python3 storyboard_shots_runtime.py --help
# Safety: local only; no network, no deletion, no external commands, no secrets;
#         writes only to an explicit --output path, otherwise prints to stdout.
"""Estimate runtime from storyboard shot count and average length.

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
    total=a.shots*a.avg_seconds
    return f"estimated runtime={total:.1f} s = {total/60:.2f} min"

def main():
    p = argparse.ArgumentParser(description='Estimate runtime from storyboard shot count and average length.')
    p.add_argument("--shots", type=int, default=120, help='Number of shots')
    p.add_argument("--avg-seconds", type=float, default=4, help='Average shot seconds')
    p.add_argument("-o", "--output", help="Write result to this path instead of stdout")
    a = p.parse_args()
    emit(a, run(a))

if __name__ == "__main__":
    main()
