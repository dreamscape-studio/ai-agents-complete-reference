#!/usr/bin/env python3
# meeting_cost_calculator_office.py
# Source: original (written for this reference collection; not collected from an external project)
# Author: ai-agents-complete-reference contributors
# Licence: MIT
# Source URL: none (original work)
# Usage: python3 meeting_cost_calculator_office.py --help
# Safety: local only; no network, no deletion, no external commands, no secrets;
#         writes only to an explicit --output path, otherwise prints to stdout.
"""Compute the salary cost of a meeting.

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
    cost=a.people*a.avg_hourly_cost*a.minutes/60
    return f"meeting cost approx {cost:.2f} ({a.people} people x {a.minutes:g} min)"

def main():
    p = argparse.ArgumentParser(description='Compute the salary cost of a meeting.')
    p.add_argument("--people", type=int, default=6, help='Attendees')
    p.add_argument("--avg-hourly-cost", type=float, default=45, help='Average hourly cost per person')
    p.add_argument("--minutes", type=float, default=60, help='Meeting minutes')
    p.add_argument("-o", "--output", help="Write result to this path instead of stdout")
    a = p.parse_args()
    emit(a, run(a))

if __name__ == "__main__":
    main()
