#!/usr/bin/env python3
# book_finish_estimate.py
# Source: original (written for this reference collection; not collected from an external project)
# Author: ai-agents-complete-reference contributors
# Licence: MIT
# Source URL: none (original work)
# Usage: python3 book_finish_estimate.py --help
# Safety: local only; no network, no deletion, no external commands, no secrets;
#         writes only to an explicit --output path, otherwise prints to stdout.
"""Estimate the finish date for a book from pages read per day.

Safety: reads local input only, makes no network calls, runs no external
commands, asks for no secrets, and writes only when --output is given.
"""
import argparse, sys
from pathlib import Path
from datetime import datetime, timedelta
import math

def emit(args, out):
    if not out.endswith("\n"):
        out += "\n"
    if getattr(args, "output", None):
        Path(args.output).write_text(out, encoding="utf-8")
    else:
        sys.stdout.write(out)

def run(a):
    if a.per_day <= 0:
        raise SystemExit("error: --per-day must be positive")
    remaining = max(a.pages - a.read, 0)
    days = math.ceil(remaining / a.per_day) if remaining else 0
    start = (datetime.strptime(a.start, "%Y-%m-%d").date() if a.start
             else datetime.now().date())
    finish = start + timedelta(days=days)
    return ("remaining_pages: %d\ndays_needed: %d\nfinish_date: %s"
            % (remaining, days, finish.isoformat()))

def main():
    p = argparse.ArgumentParser(description='Estimate the finish date for a book from pages read per day.')
    p.add_argument("--pages", type=int, required=True, help="Total pages")
    p.add_argument("--read", type=int, default=0, help="Pages already read (default 0)")
    p.add_argument("--per-day", type=float, required=True, help="Pages per day")
    p.add_argument("--start", default="", help="Start date YYYY-MM-DD (default today)")
    p.add_argument("-o", "--output", help="Write result to this path instead of stdout")
    a = p.parse_args()
    emit(a, run(a))

if __name__ == "__main__":
    main()
