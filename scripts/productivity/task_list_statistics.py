#!/usr/bin/env python3
# task_list_statistics.py
# Source: original (written for this reference collection; not collected from an external project)
# Author: ai-agents-complete-reference contributors
# Licence: MIT
# Source URL: none (original work)
# Usage: python3 task_list_statistics.py --help
# Safety: local only; no network, no deletion, no external commands, no secrets;
#         writes only to an explicit --output path, otherwise prints to stdout.
"""Statistics for a Markdown task list (- [ ] open, - [x] done).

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
    open_tasks = re.findall(r"^\s*-\s*\[ \]\s*(.*)$", text, re.M)
    done_tasks = re.findall(r"^\s*-\s*\[[xX]\]\s*(.*)$", text, re.M)
    total = len(open_tasks) + len(done_tasks)
    pct = 100.0 * len(done_tasks) / total if total else 0.0
    lines = ["open: %d" % len(open_tasks), "done: %d" % len(done_tasks),
             "total: %d" % total, "completion: %.1f%%" % pct]
    if open_tasks:
        lines.append("next open tasks:")
        lines += ["  - " + t for t in open_tasks[:5]]
    return "\n".join(lines)

def main():
    p = argparse.ArgumentParser(description='Statistics for a Markdown task list (- [ ] open, - [x] done).')
    p.add_argument("input", nargs="?", help="Input file, or omit / use - to read stdin")
    p.add_argument("-o", "--output", help="Write result to this path instead of stdout")
    a = p.parse_args()
    emit(a, transform(read_input(a), a))

if __name__ == "__main__":
    main()
