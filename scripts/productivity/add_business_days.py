#!/usr/bin/env python3
# add_business_days.py
# Source: original (written for this reference collection; not collected from an external project)
# Author: ai-agents-complete-reference contributors
# Licence: MIT
# Source URL: none (original work)
# Usage: python3 add_business_days.py --help
# Safety: local only; no network, no deletion, no external commands, no secrets;
#         writes only to an explicit --output path, otherwise prints to stdout.
"""Add N business days (Mon-Fri) to a date.

Safety: reads local input only, makes no network calls, runs no external
commands, asks for no secrets, and writes only when --output is given.
"""
import argparse, sys
from pathlib import Path
from datetime import datetime, timedelta

def emit(args, out):
    if not out.endswith("\n"):
        out += "\n"
    if getattr(args, "output", None):
        Path(args.output).write_text(out, encoding="utf-8")
    else:
        sys.stdout.write(out)

def run(a):
    try:
        day = datetime.strptime(a.date, "%Y-%m-%d").date()
    except ValueError:
        raise SystemExit("error: --date must be YYYY-MM-DD")
    step = 1 if a.days >= 0 else -1
    remaining = abs(a.days)
    while remaining:
        day += timedelta(days=step)
        if day.weekday() < 5:
            remaining -= 1
    return day.isoformat()

def main():
    p = argparse.ArgumentParser(description='Add N business days (Mon-Fri) to a date.')
    p.add_argument("--date", required=True, help="Start date YYYY-MM-DD")
    p.add_argument("--days", type=int, required=True, help="Business days to add (may be negative)")
    p.add_argument("-o", "--output", help="Write result to this path instead of stdout")
    a = p.parse_args()
    emit(a, run(a))

if __name__ == "__main__":
    main()
