#!/usr/bin/env python3
# text_diff_summary.py
# Source: original (written for this reference collection; not collected from an external project)
# Author: ai-agents-complete-reference contributors
# Licence: MIT
# Source URL: none (original work)
# Usage: python3 text_diff_summary.py --help
# Safety: local only; no network, no deletion, no external commands, no secrets;
#         writes only to an explicit --output path, otherwise prints to stdout.
"""Summarise differences between two text files (similarity, added/dropped lines).

Safety: reads local input only, makes no network calls, runs no external
commands, asks for no secrets, and writes only when --output is given.
"""
import argparse, sys
from pathlib import Path
import difflib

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

def transform(t1, t2, a):
    l1, l2 = t1.splitlines(), t2.splitlines()
    ratio = difflib.SequenceMatcher(None, l1, l2).ratio()
    diff = list(difflib.unified_diff(l1, l2, lineterm=""))
    added = sum(1 for d in diff if d.startswith("+") and not d.startswith("+++"))
    dropped = sum(1 for d in diff if d.startswith("-") and not d.startswith("---"))
    return ("lines_first: %d\nlines_second: %d\nsimilarity: %.4f\nadded_lines: %d\ndropped_lines: %d"
            % (len(l1), len(l2), ratio, added, dropped))

def main():
    p = argparse.ArgumentParser(description='Summarise differences between two text files (similarity, added/dropped lines).')
    p.add_argument("first", help="First input text file")
    p.add_argument("second", help="Second input text file")
    p.add_argument("-o", "--output", help="Write result to this path instead of stdout")
    a = p.parse_args()
    t1 = Path(a.first).read_text(encoding="utf-8-sig", errors="replace")
    t2 = Path(a.second).read_text(encoding="utf-8-sig", errors="replace")
    emit(a, transform(t1, t2, a))

if __name__ == "__main__":
    main()
