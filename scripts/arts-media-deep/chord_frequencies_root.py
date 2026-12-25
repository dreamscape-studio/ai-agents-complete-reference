#!/usr/bin/env python3
# chord_frequencies_root.py
# Source: original (written for this reference collection; not collected from an external project)
# Author: ai-agents-complete-reference contributors
# Licence: MIT
# Source URL: none (original work)
# Usage: python3 chord_frequencies_root.py --help
# Safety: local only; no network, no deletion, no external commands, no secrets;
#         writes only to an explicit --output path, otherwise prints to stdout.
"""List root, third and fifth frequencies of a major chord.

Safety: reads local input only, makes no network calls, runs no external
commands, asks for no secrets, and writes only when --output is given.
All arguments have demo defaults, so running with no arguments works.
"""
import argparse, math, sys
from pathlib import Path


def emit(args, out):
    if not out.endswith("\n"):
        out += "\n"
    if getattr(args, "output", None):
        Path(args.output).write_text(out, encoding="utf-8")
    else:
        sys.stdout.write(out)

def run(a):
    third=a.root_hz*2**(4/12); fifth=a.root_hz*2**(7/12)
    return f"major triad: root={a.root_hz:.2f} Hz, third={third:.2f} Hz, fifth={fifth:.2f} Hz"

def main():
    p = argparse.ArgumentParser(description='List root, third and fifth frequencies of a major chord.')
    p.add_argument("--root-hz", type=float, default=261.63, help='Root frequency Hz')
    p.add_argument("-o", "--output", help="Write result to this path instead of stdout")
    a = p.parse_args()
    emit(a, run(a))

if __name__ == "__main__":
    main()
