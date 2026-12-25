#!/usr/bin/env python3
# time_duration_sum.py
# Source: original (written for this reference collection; not collected from an external project)
# Author: ai-agents-complete-reference contributors
# Licence: MIT
# Source URL: none (original work)
# Usage: python3 time_duration_sum.py --help
# Safety: local only; no network, no deletion, no external commands, no secrets;
#         writes only to an explicit --output path, otherwise prints to stdout.
"""Sum durations written as HH:MM or plain minutes, one per line.

Safety: reads local input only, makes no network calls, runs no external
commands, asks for no secrets, and writes only when --output is given.
"""
import argparse, sys
from pathlib import Path
import re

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
    total = 0
    for ln in text.splitlines():
        s = ln.strip()
        if not s:
            continue
        m = re.fullmatch(r"(\d+):([0-5]\d)", s)
        if m:
            total += int(m.group(1)) * 60 + int(m.group(2))
        elif s.isdigit():
            total += int(s)
        else:
            raise SystemExit("error: expected HH:MM or minutes, got %r" % s)
    return "total_minutes: %d\ntotal: %d:%02d" % (total, total // 60, total % 60)

def main():
    p = argparse.ArgumentParser(description='Sum durations written as HH:MM or plain minutes, one per line.')
    p.add_argument("input", nargs="?", help="Input file, or omit / use - to read stdin")
    p.add_argument("-o", "--output", help="Write result to this path instead of stdout")
    a = p.parse_args()
    emit(a, transform(read_input(a), a))

if __name__ == "__main__":
    main()
