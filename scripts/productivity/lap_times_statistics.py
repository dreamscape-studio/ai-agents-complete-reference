#!/usr/bin/env python3
# lap_times_statistics.py
# Source: original (written for this reference collection; not collected from an external project)
# Author: ai-agents-complete-reference contributors
# Licence: MIT
# Source URL: none (original work)
# Usage: python3 lap_times_statistics.py --help
# Safety: local only; no network, no deletion, no external commands, no secrets;
#         writes only to an explicit --output path, otherwise prints to stdout.
"""Statistics for lap times written as MM:SS or seconds.

Safety: reads local input only, makes no network calls, runs no external
commands, asks for no secrets, and writes only when --output is given.
"""
import argparse, sys
from pathlib import Path
import re, statistics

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
    laps = []
    for ln in text.splitlines():
        s = ln.strip()
        if not s:
            continue
        m = re.fullmatch(r"(\d+):([0-5]\d(?:\.\d+)?)", s)
        if m:
            laps.append(int(m.group(1)) * 60 + float(m.group(2)))
        else:
            laps.append(float(s))
    if not laps:
        return "no lap times"
    return ("laps: %d\nfastest_seconds: %.2f\nslowest_seconds: %.2f\n"
            "average_seconds: %.2f\ntotal_seconds: %.2f"
            % (len(laps), min(laps), max(laps), statistics.fmean(laps), sum(laps)))

def main():
    p = argparse.ArgumentParser(description='Statistics for lap times written as MM:SS or seconds.')
    p.add_argument("input", nargs="?", help="Input file, or omit / use - to read stdin")
    p.add_argument("-o", "--output", help="Write result to this path instead of stdout")
    a = p.parse_args()
    emit(a, transform(read_input(a), a))

if __name__ == "__main__":
    main()
