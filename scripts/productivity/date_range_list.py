#!/usr/bin/env python3
# date_range_list.py
# Source: original (written for this reference collection; not collected from an external project)
# Author: ai-agents-complete-reference contributors
# Licence: MIT
# Source URL: none (original work)
# Usage: python3 date_range_list.py --help
# Safety: local only; no network, no deletion, no external commands, no secrets;
#         writes only to an explicit --output path, otherwise prints to stdout.
"""List dates in a range with a step in days.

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

def parse(s):
    try:
        return datetime.strptime(s, "%Y-%m-%d").date()
    except ValueError:
        raise SystemExit("error: dates must be YYYY-MM-DD")
def run(a):
    if a.step == 0:
        raise SystemExit("error: --step must not be 0")
    start, end = parse(a.start), parse(a.end)
    out, day = [], start
    while (day <= end) if a.step > 0 else (day >= end):
        out.append(day.isoformat())
        day += timedelta(days=a.step)
        if len(out) > 10000:
            raise SystemExit("error: range too large")
    return "\n".join(out)

def main():
    p = argparse.ArgumentParser(description='List dates in a range with a step in days.')
    p.add_argument("--start", required=True, help="Start date YYYY-MM-DD")
    p.add_argument("--end", required=True, help="End date YYYY-MM-DD (inclusive)")
    p.add_argument("--step", type=int, default=1, help="Step in days (default 1)")
    p.add_argument("-o", "--output", help="Write result to this path instead of stdout")
    a = p.parse_args()
    emit(a, run(a))

if __name__ == "__main__":
    main()
