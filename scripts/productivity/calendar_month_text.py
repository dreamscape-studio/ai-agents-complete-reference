#!/usr/bin/env python3
# calendar_month_text.py
# Source: original (written for this reference collection; not collected from an external project)
# Author: ai-agents-complete-reference contributors
# Licence: MIT
# Source URL: none (original work)
# Usage: python3 calendar_month_text.py --help
# Safety: local only; no network, no deletion, no external commands, no secrets;
#         writes only to an explicit --output path, otherwise prints to stdout.
"""Print a text calendar for a month.

Safety: reads local input only, makes no network calls, runs no external
commands, asks for no secrets, and writes only when --output is given.
"""
import argparse, sys
from pathlib import Path
import calendar

def emit(args, out):
    if not out.endswith("\n"):
        out += "\n"
    if getattr(args, "output", None):
        Path(args.output).write_text(out, encoding="utf-8")
    else:
        sys.stdout.write(out)

def run(a):
    if not 1 <= a.month <= 12:
        raise SystemExit("error: --month must be 1-12")
    return calendar.month(a.year, a.month).rstrip()

def main():
    p = argparse.ArgumentParser(description='Print a text calendar for a month.')
    p.add_argument("--year", type=int, required=True, help="Year, e.g. 2026")
    p.add_argument("--month", type=int, required=True, help="Month 1-12")
    p.add_argument("-o", "--output", help="Write result to this path instead of stdout")
    a = p.parse_args()
    emit(a, run(a))

if __name__ == "__main__":
    main()
