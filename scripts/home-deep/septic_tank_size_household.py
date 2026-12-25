#!/usr/bin/env python3
# septic_tank_size_household.py
# Source: original (written for this reference collection; not collected from an external project)
# Author: ai-agents-complete-reference contributors
# Licence: MIT
# Source URL: none (original work)
# Usage: python3 septic_tank_size_household.py --help
# Safety: local only; no network, no deletion, no external commands, no secrets;
#         writes only to an explicit --output path, otherwise prints to stdout.
"""Rough septic tank size from household water use.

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
    vol=a.people*a.litres_per_person_day*a.retention_days
    return f"working volume approx {vol:.0f} L (check local regulations before sizing)"

def main():
    p = argparse.ArgumentParser(description='Rough septic tank size from household water use.')
    p.add_argument("--people", type=int, default=4, help='People')
    p.add_argument("--litres-per-person-day", type=float, default=150, help='Water use L/person/day')
    p.add_argument("--retention-days", type=float, default=2, help='Retention days')
    p.add_argument("-o", "--output", help="Write result to this path instead of stdout")
    a = p.parse_args()
    emit(a, run(a))

if __name__ == "__main__":
    main()
