#!/usr/bin/env python3
# triathlon_total_time.py
# Source: original (written for this reference collection; not collected from an external project)
# Author: ai-agents-complete-reference contributors
# Licence: MIT
# Source URL: none (original work)
# Usage: python3 triathlon_total_time.py --help
# Safety: local only; no network, no deletion, no external commands, no secrets;
#         writes only to an explicit --output path, otherwise prints to stdout.
"""Total triathlon time including transitions.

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
    total=a.swim_min+a.bike_min+a.run_min+a.transition_min
    return f"total={total:.1f} min = {int(total//60)}h {total%60:.1f}m"

def main():
    p = argparse.ArgumentParser(description='Total triathlon time including transitions.')
    p.add_argument("--swim-min", type=float, default=30, help='Swim minutes')
    p.add_argument("--bike-min", type=float, default=75, help='Bike minutes')
    p.add_argument("--run-min", type=float, default=45, help='Run minutes')
    p.add_argument("--transition-min", type=float, default=4, help='Total transition minutes')
    p.add_argument("-o", "--output", help="Write result to this path instead of stdout")
    a = p.parse_args()
    emit(a, run(a))

if __name__ == "__main__":
    main()
