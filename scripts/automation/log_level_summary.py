#!/usr/bin/env python3
# log_level_summary.py
# Source: original (written for this reference collection; not collected from an external project)
# Author: ai-agents-complete-reference contributors
# Licence: MIT
# Source URL: none (original work)
# Usage: python3 log_level_summary.py --help
# Safety: local only; no network, no deletion, no external commands, no secrets;
#         writes only to an explicit --output path, otherwise prints to stdout.
"""Count log lines by level (DEBUG/INFO/WARN/ERROR/...) in a log file.

Safety: reads local input only, makes no network calls, runs no external
commands, asks for no secrets, and writes only when --output is given.
"""
import argparse, sys
from pathlib import Path
import re
from collections import Counter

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

LEVELS = ["DEBUG", "INFO", "WARN", "WARNING", "ERROR", "CRITICAL", "FATAL"]
def transform(text, a):
    counts = Counter()
    total = 0
    for ln in text.splitlines():
        if not ln.strip():
            continue
        total += 1
        hit = next((lv for lv in LEVELS if re.search(r"\b" + lv + r"\b", ln)), "OTHER")
        counts[hit] += 1
    lines = ["total_lines: %d" % total]
    lines += ["%s: %d" % (lv, counts.get(lv, 0)) for lv in LEVELS + ["OTHER"]]
    return "\n".join(lines)

def main():
    p = argparse.ArgumentParser(description='Count log lines by level (DEBUG/INFO/WARN/ERROR/...) in a log file.')
    p.add_argument("input", nargs="?", help="Input file, or omit / use - to read stdin")
    p.add_argument("-o", "--output", help="Write result to this path instead of stdout")
    a = p.parse_args()
    emit(a, transform(read_input(a), a))

if __name__ == "__main__":
    main()
