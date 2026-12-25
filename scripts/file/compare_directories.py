#!/usr/bin/env python3
# compare_directories.py
# Source: original (written for this reference collection; not collected from an external project)
# Author: ai-agents-complete-reference contributors
# Licence: MIT
# Source URL: none (original work)
# Usage: python3 compare_directories.py --help
# Safety: local only; no network, no deletion, no external commands, no secrets;
#         writes only to an explicit --output path, otherwise prints to stdout.
"""Compare two directories by relative file names (only-in-A, only-in-B, common).

Safety: reads local input only, makes no network calls, runs no external
commands, asks for no secrets, and writes only when --output is given.
"""
import argparse, sys
from pathlib import Path
import os

def emit(args, out):
    if not out.endswith("\n"):
        out += "\n"
    if getattr(args, "output", None):
        Path(args.output).write_text(out, encoding="utf-8")
    else:
        sys.stdout.write(out)

def add_args(p):
    p.add_argument("first", help="First directory")
    p.add_argument("second", help="Second directory")
def names(root):
    out = set()
    for dirpath, dirnames, filenames in os.walk(root):
        dirnames[:] = [d for d in dirnames if d != ".git"]
        for f in filenames:
            out.add(str((Path(dirpath) / f).relative_to(root)))
    return out
def run(a):
    na, nb = names(Path(a.first)), names(Path(a.second))
    lines = ["only in first (%d):" % len(na - nb)] + ["  " + x for x in sorted(na - nb)]
    lines += ["only in second (%d):" % len(nb - na)] + ["  " + x for x in sorted(nb - na)]
    lines += ["common: %d" % len(na & nb)]
    return "\n".join(lines)

def main():
    p = argparse.ArgumentParser(description='Compare two directories by relative file names (only-in-A, only-in-B, common).')
    if "add_args" in globals():
        add_args(p)
    p.add_argument("-o", "--output", help="Write result to this path instead of stdout")
    a = p.parse_args()
    emit(a, run(a))

if __name__ == "__main__":
    main()
