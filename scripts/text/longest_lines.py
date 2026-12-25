#!/usr/bin/env python3
# longest_lines.py
# Source: original (written for this reference collection; not collected from an external project)
# Author: ai-agents-complete-reference contributors
# Licence: MIT
# Source URL: none (original work)
# Usage: python3 longest_lines.py --help
# Safety: local only; no network, no deletion, no external commands, no secrets;
#         writes only to an explicit --output path, otherwise prints to stdout.
"""List the longest lines with their lengths.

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
    ranked = sorted(lines, key=len, reverse=True)[:max(a.top, 0)]
    return ["%d\t%s" % (len(ln), ln) for ln in ranked]

def main():
    p = argparse.ArgumentParser(description='List the longest lines with their lengths.')
    p.add_argument("input", nargs="?", help="Input file, or omit / use - to read stdin")
    p.add_argument("--top", type=int, default=10, help="How many lines to list (default 10)")
    p.add_argument("-o", "--output", help="Write result to this path instead of stdout")
    a = p.parse_args()
    result = transform(read_input(a).splitlines(), a)
    emit(a, "\n".join(result))

if __name__ == "__main__":
    main()
