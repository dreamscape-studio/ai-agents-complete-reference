#!/usr/bin/env python3
# percentage_change_calculator.py
# Source: original (written for this reference collection; not collected from an external project)
# Author: ai-agents-complete-reference contributors
# Licence: MIT
# Source URL: none (original work)
# Usage: python3 percentage_change_calculator.py --help
# Safety: local only; no network, no deletion, no external commands, no secrets;
#         writes only to an explicit --output path, otherwise prints to stdout.
"""Percentage change from an old value to a new value.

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
    if a.old == 0:
        raise SystemExit("error: old value must not be 0")
    change = (a.new - a.old) / abs(a.old) * 100
    return "change: %+.2f%% (absolute %+.4g)" % (change, a.new - a.old)

def main():
    p = argparse.ArgumentParser(description='Percentage change from an old value to a new value.')
    p.add_argument("old", type=float, help="Old value")
    p.add_argument("new", type=float, help="New value")
    p.add_argument("-o", "--output", help="Write result to this path instead of stdout")
    a = p.parse_args()
    emit(a, run(a))

if __name__ == "__main__":
    main()
