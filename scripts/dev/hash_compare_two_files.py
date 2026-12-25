#!/usr/bin/env python3
# hash_compare_two_files.py
# Source: original (written for this reference collection; not collected from an external project)
# Author: ai-agents-complete-reference contributors
# Licence: MIT
# Source URL: none (original work)
# Usage: python3 hash_compare_two_files.py --help
# Safety: local only; no network, no deletion, no external commands, no secrets;
#         writes only to an explicit --output path, otherwise prints to stdout.
"""Compare two files by SHA-256 and say whether they are identical.

Safety: reads local input only, makes no network calls, runs no external
commands, asks for no secrets, and writes only when --output is given.
"""
import argparse, sys
from pathlib import Path
import hashlib

def emit(args, out):
    if not out.endswith("\n"):
        out += "\n"
    if getattr(args, "output", None):
        Path(args.output).write_text(out, encoding="utf-8")
    else:
        sys.stdout.write(out)

def add_args(p):
    p.add_argument("first", help="First file")
    p.add_argument("second", help="Second file")
def run(a):
    h1 = hashlib.sha256(Path(a.first).read_bytes()).hexdigest()
    h2 = hashlib.sha256(Path(a.second).read_bytes()).hexdigest()
    return "first:  %s\nsecond: %s\nidentical: %s" % (h1, h2, "yes" if h1 == h2 else "no")

def main():
    p = argparse.ArgumentParser(description='Compare two files by SHA-256 and say whether they are identical.')
    if "add_args" in globals():
        add_args(p)
    p.add_argument("-o", "--output", help="Write result to this path instead of stdout")
    a = p.parse_args()
    emit(a, run(a))

if __name__ == "__main__":
    main()
