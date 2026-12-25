#!/usr/bin/env python3
# reminder_schedule_generator.py
# Source: original (written for this reference collection; not collected from an external project)
# Author: ai-agents-complete-reference contributors
# Licence: MIT
# Source URL: none (original work)
# Usage: python3 reminder_schedule_generator.py --help
# Safety: local only; no network, no deletion, no external commands, no secrets;
#         writes only to an explicit --output path, otherwise prints to stdout.
"""Generate a list of reminder dates every N days.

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
        day = datetime.strptime(a.start, "%Y-%m-%d").date()
    except ValueError:
        raise SystemExit("error: --start must be YYYY-MM-DD")
    if a.every_days < 1:
        raise SystemExit("error: --every-days must be at least 1")
    return "\n".join("%s  %s" % ((day + timedelta(days=i * a.every_days)).isoformat(), a.label)
                     for i in range(max(a.count, 0)))

def main():
    p = argparse.ArgumentParser(description='Generate a list of reminder dates every N days.')
    p.add_argument("--start", required=True, help="First date YYYY-MM-DD")
    p.add_argument("--every-days", type=int, default=7, help="Interval in days (default 7)")
    p.add_argument("--count", type=int, default=5, help="How many reminders (default 5)")
    p.add_argument("--label", default="Reminder", help="Reminder label")
    p.add_argument("-o", "--output", help="Write result to this path instead of stdout")
    a = p.parse_args()
    emit(a, run(a))

if __name__ == "__main__":
    main()
