#!/usr/bin/env python3
# habit_tracker_grid.py
# Source: original (written for this reference collection; not collected from an external project)
# Author: ai-agents-complete-reference contributors
# Licence: MIT
# Source URL: none (original work)
# Usage: python3 habit_tracker_grid.py --help
# Safety: local only; no network, no deletion, no external commands, no secrets;
#         writes only to an explicit --output path, otherwise prints to stdout.
"""Generate a Markdown habit-tracker grid for habits over N days.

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
    habits = [h.strip() for h in a.habits.split(",") if h.strip()]
    if a.start:
        try:
            start = datetime.strptime(a.start, "%Y-%m-%d").date()
        except ValueError:
            raise SystemExit("error: --start must be YYYY-MM-DD")
        labels = [(start + timedelta(days=i)).strftime("%m-%d") for i in range(a.days)]
    else:
        labels = ["Day %d" % (i + 1) for i in range(a.days)]
    lines = ["| Habit | " + " | ".join(labels) + " |",
             "| --- | " + " | ".join("---" for _ in labels) + " |"]
    for habit in habits:
        lines.append("| %s | %s |" % (habit, " | ".join("[ ]" for _ in labels)))
    return "\n".join(lines)

def main():
    p = argparse.ArgumentParser(description='Generate a Markdown habit-tracker grid for habits over N days.')
    p.add_argument("--habits", required=True, help="Comma-separated habit names")
    p.add_argument("--days", type=int, default=7, help="Number of days (default 7)")
    p.add_argument("--start", default="", help="Start date YYYY-MM-DD (optional)")
    p.add_argument("-o", "--output", help="Write result to this path instead of stdout")
    a = p.parse_args()
    emit(a, run(a))

if __name__ == "__main__":
    main()
