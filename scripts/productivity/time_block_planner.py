#!/usr/bin/env python3
# time_block_planner.py
# Source: original (written for this reference collection; not collected from an external project)
# Author: ai-agents-complete-reference contributors
# Licence: MIT
# Source URL: none (original work)
# Usage: python3 time_block_planner.py --help
# Safety: local only; no network, no deletion, no external commands, no secrets;
#         writes only to an explicit --output path, otherwise prints to stdout.
"""Plan a day from tasks with durations (lines like 'Write report | 60').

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

def read_input(args):
    if getattr(args, "input", None) and args.input != "-":
        return Path(args.input).read_text(encoding="utf-8-sig", errors="replace")
    return sys.stdin.read()

def transform(text, a):
    try:
        t = datetime.strptime(a.start, "%H:%M")
    except ValueError:
        raise SystemExit("error: --start must be HH:MM")
    lines = []
    for ln in text.splitlines():
        if not ln.strip():
            continue
        if "|" not in ln:
            raise SystemExit("error: expected 'task | minutes', got %r" % ln)
        name, minutes = ln.rsplit("|", 1)
        minutes = int(minutes.strip())
        end = t + timedelta(minutes=minutes)
        lines.append("%s-%s  %s (%d min)" % (t.strftime("%H:%M"), end.strftime("%H:%M"),
                                             name.strip(), minutes))
        t = end
    lines.append("finishes at %s" % t.strftime("%H:%M"))
    return "\n".join(lines)

def main():
    p = argparse.ArgumentParser(description="Plan a day from tasks with durations (lines like 'Write report | 60').")
    p.add_argument("input", nargs="?", help="Input file, or omit / use - to read stdin")
    p.add_argument("--start", default="09:00", help="Start time HH:MM (default 09:00)")
    p.add_argument("-o", "--output", help="Write result to this path instead of stdout")
    a = p.parse_args()
    emit(a, transform(read_input(a), a))

if __name__ == "__main__":
    main()
