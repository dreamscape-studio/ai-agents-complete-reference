#!/usr/bin/env python3
# common_lines_two_files.py
# Source: original (written for this reference collection; not collected from an external project)
# Author: ai-agents-complete-reference contributors
# Licence: MIT
# Source URL: none (original work)
# Usage: python3 common_lines_two_files.py --help
# Safety: local only; no network, no deletion, no external commands, no secrets;
#         writes only to an explicit --output path, otherwise prints to stdout.
"""Print lines that appear in both files, in first-file order.

Safety: reads local input only, makes no network calls, runs no external
commands, asks for no secrets, and writes only when --output is given.
"""
import argparse, sys
from pathlib import Path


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
    in_second = set(t2.splitlines())
    seen, out = set(), []
    for ln in t1.splitlines():
        if ln in in_second and ln not in seen:
            seen.add(ln); out.append(ln)
    return "\n".join(out)

def main():
    p = argparse.ArgumentParser(description='Print lines that appear in both files, in first-file order.')
    p.add_argument("first", help="First input text file")
    p.add_argument("second", help="Second input text file")
    p.add_argument("-o", "--output", help="Write result to this path instead of stdout")
    a = p.parse_args()
    t1 = Path(a.first).read_text(encoding="utf-8-sig", errors="replace")
    t2 = Path(a.second).read_text(encoding="utf-8-sig", errors="replace")
    emit(a, transform(t1, t2, a))

if __name__ == "__main__":
    main()
