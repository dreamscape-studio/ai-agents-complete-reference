#!/usr/bin/env python3
# deadline_countdown.py
# Source: original (written for this reference collection; not collected from an external project)
# Author: ai-agents-complete-reference contributors
# Licence: MIT
# Source URL: none (original work)
# Usage: python3 deadline_countdown.py --help
# Safety: local only; no network, no deletion, no external commands, no secrets;
#         writes only to an explicit --output path, otherwise prints to stdout.
"""Days remaining until a deadline date.

Safety: reads local input only, makes no network calls, runs no external
commands, asks for no secrets, and writes only when --output is given.
"""
import argparse, sys
from pathlib import Path
from datetime import datetime

def emit(args, out):
    if not out.endswith("\n"):
        out += "\n"
    if getattr(args, "output", None):
        Path(args.output).write_text(out, encoding="utf-8")
    else:
        sys.stdout.write(out)

def parse(s, label):
    try:
        return datetime.strptime(s, "%Y-%m-%d").date()
    except ValueError:
        raise SystemExit("error: %s must be YYYY-MM-DD" % label)
def run(a):
    deadline = parse(a.date, "--date")
    today = parse(a.today, "--today") if a.today else datetime.now().date()
    delta = (deadline - today).days
    if delta > 0:
        return "%d day(s) until %s" % (delta, a.date)
    if delta == 0:
        return "deadline is today (%s)" % a.date
    return "deadline %s passed %d day(s) ago" % (a.date, -delta)

def main():
    p = argparse.ArgumentParser(description='Days remaining until a deadline date.')
    p.add_argument("--date", required=True, help="Deadline, YYYY-MM-DD")
    p.add_argument("--today", default="", help="Reference date YYYY-MM-DD (default: today)")
    p.add_argument("-o", "--output", help="Write result to this path instead of stdout")
    a = p.parse_args()
    emit(a, run(a))

if __name__ == "__main__":
    main()
