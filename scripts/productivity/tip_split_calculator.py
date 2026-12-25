#!/usr/bin/env python3
# tip_split_calculator.py
# Source: original (written for this reference collection; not collected from an external project)
# Author: ai-agents-complete-reference contributors
# Licence: MIT
# Source URL: none (original work)
# Usage: python3 tip_split_calculator.py --help
# Safety: local only; no network, no deletion, no external commands, no secrets;
#         writes only to an explicit --output path, otherwise prints to stdout.
"""Split a bill plus tip between people.

Safety: reads local input only, makes no network calls, runs no external
commands, asks for no secrets, and writes only when --output is given.
"""
import argparse, sys
from pathlib import Path


def emit(args, out):
    if not out.endswith("\n"):
        out += "\n"
    if getattr(args, "output", None):
        Path(args.output).write_text(out, encoding="utf-8")
    else:
        sys.stdout.write(out)

def run(a):
    if a.people < 1:
        raise SystemExit("error: --people must be at least 1")
    tip = a.bill * a.tip_percent / 100.0
    total = a.bill + tip
    return ("bill: %.2f\ntip: %.2f\ntotal: %.2f\nper_person: %.2f"
            % (a.bill, tip, total, total / a.people))

def main():
    p = argparse.ArgumentParser(description='Split a bill plus tip between people.')
    p.add_argument("--bill", type=float, required=True, help="Bill amount")
    p.add_argument("--tip-percent", type=float, default=10, help="Tip percent (default 10)")
    p.add_argument("--people", type=int, default=1, help="Number of people (default 1)")
    p.add_argument("-o", "--output", help="Write result to this path instead of stdout")
    a = p.parse_args()
    emit(a, run(a))

if __name__ == "__main__":
    main()
