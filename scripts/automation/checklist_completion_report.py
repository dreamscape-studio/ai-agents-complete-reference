#!/usr/bin/env python3
# checklist_completion_report.py
# Source: original (written for this reference collection; not collected from an external project)
# Author: ai-agents-complete-reference contributors
# Licence: MIT
# Source URL: none (original work)
# Usage: python3 checklist_completion_report.py --help
# Safety: local only; no network, no deletion, no external commands, no secrets;
#         writes only to an explicit --output path, otherwise prints to stdout.
"""Completion report for a Markdown checklist file.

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

def transform(text, a):
    done = len(re.findall(r"^\s*-\s*\[[xX]\]", text, re.M))
    open_ = len(re.findall(r"^\s*-\s*\[ \]", text, re.M))
    total = done + open_
    pct = 100.0 * done / total if total else 0.0
    filled = int(pct / 5)
    return ("done: %d\nopen: %d\ncompletion: %.1f%%\n[%s%s]"
            % (done, open_, pct, "#" * filled, "-" * (20 - filled)))

def main():
    p = argparse.ArgumentParser(description='Completion report for a Markdown checklist file.')
    p.add_argument("input", nargs="?", help="Input file, or omit / use - to read stdin")
    p.add_argument("-o", "--output", help="Write result to this path instead of stdout")
    a = p.parse_args()
    emit(a, transform(read_input(a), a))

if __name__ == "__main__":
    main()
