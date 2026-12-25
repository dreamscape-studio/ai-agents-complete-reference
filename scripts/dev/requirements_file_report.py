#!/usr/bin/env python3
# requirements_file_report.py
# Source: original (written for this reference collection; not collected from an external project)
# Author: ai-agents-complete-reference contributors
# Licence: MIT
# Source URL: none (original work)
# Usage: python3 requirements_file_report.py --help
# Safety: local only; no network, no deletion, no external commands, no secrets;
#         writes only to an explicit --output path, otherwise prints to stdout.
"""Summarise a pip requirements file: pinned vs unpinned packages.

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

def transform(lines, a):
    pinned, unpinned = [], []
    for ln in lines:
        s = ln.strip()
        if not s or s.startswith("#"):
            continue
        name = re.split(r"[<>=!~\[\s;]", s)[0]
        (pinned if "==" in s else unpinned).append(s if "==" in s else name)
    out = ["pinned (%d):" % len(pinned)] + ["  " + x for x in pinned]
    out += ["unpinned (%d):" % len(unpinned)] + ["  " + x for x in unpinned]
    return out

def main():
    p = argparse.ArgumentParser(description='Summarise a pip requirements file: pinned vs unpinned packages.')
    p.add_argument("input", nargs="?", help="Input file, or omit / use - to read stdin")
    p.add_argument("-o", "--output", help="Write result to this path instead of stdout")
    a = p.parse_args()
    result = transform(read_input(a).splitlines(), a)
    emit(a, "\n".join(result))

if __name__ == "__main__":
    main()
