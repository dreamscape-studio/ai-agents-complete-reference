#!/usr/bin/env python3
# pomodoro_plan_generator.py
# Source: original (written for this reference collection; not collected from an external project)
# Author: ai-agents-complete-reference contributors
# Licence: MIT
# Source URL: none (original work)
# Usage: python3 pomodoro_plan_generator.py --help
# Safety: local only; no network, no deletion, no external commands, no secrets;
#         writes only to an explicit --output path, otherwise prints to stdout.
"""Generate a Pomodoro focus/break schedule starting at a given time.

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
        t = datetime.strptime(a.start, "%H:%M")
    except ValueError:
        raise SystemExit("error: --start must be HH:MM")
    lines = []
    for i in range(1, a.cycles + 1):
        end = t + timedelta(minutes=a.work)
        lines.append("%s-%s  focus %d" % (t.strftime("%H:%M"), end.strftime("%H:%M"), i))
        t = end
        rest = a.long_break if i == a.cycles else a.break_minutes
        end = t + timedelta(minutes=rest)
        lines.append("%s-%s  %s" % (t.strftime("%H:%M"), end.strftime("%H:%M"),
                                    "long break" if i == a.cycles else "break"))
        t = end
    return "\n".join(lines)

def main():
    p = argparse.ArgumentParser(description='Generate a Pomodoro focus/break schedule starting at a given time.')
    p.add_argument("--cycles", type=int, default=4, help="Focus cycles (default 4)")
    p.add_argument("--work", type=int, default=25, help="Focus minutes (default 25)")
    p.add_argument("--break-minutes", type=int, default=5, help="Break minutes (default 5)")
    p.add_argument("--long-break", type=int, default=15, help="Long break after last cycle (default 15)")
    p.add_argument("--start", default="09:00", help="Start time HH:MM (default 09:00)")
    p.add_argument("-o", "--output", help="Write result to this path instead of stdout")
    a = p.parse_args()
    emit(a, run(a))

if __name__ == "__main__":
    main()
