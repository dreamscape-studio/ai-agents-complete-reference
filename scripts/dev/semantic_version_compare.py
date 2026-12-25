#!/usr/bin/env python3
# semantic_version_compare.py
# Source: original (written for this reference collection; not collected from an external project)
# Author: ai-agents-complete-reference contributors
# Licence: MIT
# Source URL: none (original work)
# Usage: python3 semantic_version_compare.py --help
# Safety: local only; no network, no deletion, no external commands, no secrets;
#         writes only to an explicit --output path, otherwise prints to stdout.
"""Compare two semantic versions and say which is newer.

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

def parse(v):
    m = re.fullmatch(r"v?(\d+)\.(\d+)\.(\d+)", v.strip())
    if not m:
        raise SystemExit("error: expected a version like 1.2.3, got %r" % v)
    return tuple(map(int, m.groups()))
def run(a):
    x, y = parse(a.first), parse(a.second)
    if x == y:
        return "%s equals %s" % (a.first, a.second)
    newer = a.first if x > y else a.second
    return "%s is newer" % newer

def main():
    p = argparse.ArgumentParser(description='Compare two semantic versions and say which is newer.')
    p.add_argument("first", help="First version, e.g. 1.2.3")
    p.add_argument("second", help="Second version, e.g. 1.10.0")
    p.add_argument("-o", "--output", help="Write result to this path instead of stdout")
    a = p.parse_args()
    emit(a, run(a))

if __name__ == "__main__":
    main()
