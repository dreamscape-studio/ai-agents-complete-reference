#!/usr/bin/env python3
# meeting_agenda_generator.py
# Source: original (written for this reference collection; not collected from an external project)
# Author: ai-agents-complete-reference contributors
# Licence: MIT
# Source URL: none (original work)
# Usage: python3 meeting_agenda_generator.py --help
# Safety: local only; no network, no deletion, no external commands, no secrets;
#         writes only to an explicit --output path, otherwise prints to stdout.
"""Build a timed meeting agenda from a list of topics, one per line.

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
    topics = [ln.strip() for ln in lines if ln.strip()]
    if not topics:
        return ["# " + a.title, "", "(no topics given)"]
    per = a.minutes // len(topics)
    out = ["# %s (%d minutes)" % (a.title, a.minutes), ""]
    elapsed = 0
    for i, topic in enumerate(topics, 1):
        slot = a.minutes - elapsed if i == len(topics) else per
        out.append("%d. [%d min] %s" % (i, slot, topic))
        elapsed += slot
    return out

def main():
    p = argparse.ArgumentParser(description='Build a timed meeting agenda from a list of topics, one per line.')
    p.add_argument("input", nargs="?", help="Input file, or omit / use - to read stdin")
    p.add_argument("--minutes", type=int, default=60, help="Total meeting minutes (default 60)")
    p.add_argument("--title", default="Meeting", help="Meeting title")
    p.add_argument("-o", "--output", help="Write result to this path instead of stdout")
    a = p.parse_args()
    result = transform(read_input(a).splitlines(), a)
    emit(a, "\n".join(result))

if __name__ == "__main__":
    main()
