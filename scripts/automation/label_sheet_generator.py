#!/usr/bin/env python3
# label_sheet_generator.py
# Source: original (written for this reference collection; not collected from an external project)
# Author: ai-agents-complete-reference contributors
# Licence: MIT
# Source URL: none (original work)
# Usage: python3 label_sheet_generator.py --help
# Safety: local only; no network, no deletion, no external commands, no secrets;
#         writes only to an explicit --output path, otherwise prints to stdout.
"""Lay out text labels in a fixed-column grid for printing.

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

def transform(lines, a):
    items = [ln.strip() for ln in lines if ln.strip()]
    if not items:
        return []
    cols = max(a.columns, 1)
    width = max(len(x) for x in items) + 2
    out = []
    for i in range(0, len(items), cols):
        out.append("".join(x.ljust(width) for x in items[i:i + cols]).rstrip())
    return out

def main():
    p = argparse.ArgumentParser(description='Lay out text labels in a fixed-column grid for printing.')
    p.add_argument("input", nargs="?", help="Input file, or omit / use - to read stdin")
    p.add_argument("--columns", type=int, default=3, help="Labels per row (default 3)")
    p.add_argument("-o", "--output", help="Write result to this path instead of stdout")
    a = p.parse_args()
    result = transform(read_input(a).splitlines(), a)
    emit(a, "\n".join(result))

if __name__ == "__main__":
    main()
