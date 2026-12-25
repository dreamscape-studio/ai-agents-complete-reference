#!/usr/bin/env python3
# reading_time_estimate.py
# Source: original (written for this reference collection; not collected from an external project)
# Author: ai-agents-complete-reference contributors
# Licence: MIT
# Source URL: none (original work)
# Usage: python3 reading_time_estimate.py --help
# Safety: local only; no network, no deletion, no external commands, no secrets;
#         writes only to an explicit --output path, otherwise prints to stdout.
"""Estimate reading time from the word count.

Safety: reads local input only, makes no network calls, runs no external
commands, asks for no secrets, and writes only when --output is given.
"""
import argparse, sys
from pathlib import Path
import math, re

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
    words = len(re.findall(r"\S+", text))
    minutes = words / a.wpm if a.wpm > 0 else 0
    return "words: %d\nwords_per_minute: %d\nminutes: %.2f\nrounded_up_minutes: %d" % (
        words, a.wpm, minutes, math.ceil(minutes))

def main():
    p = argparse.ArgumentParser(description='Estimate reading time from the word count.')
    p.add_argument("input", nargs="?", help="Input file, or omit / use - to read stdin")
    p.add_argument("--wpm", type=int, default=200, help="Words per minute (default 200)")
    p.add_argument("-o", "--output", help="Write result to this path instead of stdout")
    a = p.parse_args()
    emit(a, transform(read_input(a), a))

if __name__ == "__main__":
    main()
