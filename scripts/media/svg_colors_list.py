#!/usr/bin/env python3
# svg_colors_list.py
# Source: original (written for this reference collection; not collected from an external project)
# Author: ai-agents-complete-reference contributors
# Licence: MIT
# Source URL: none (original work)
# Usage: python3 svg_colors_list.py --help
# Safety: local only; no network, no deletion, no external commands, no secrets;
#         writes only to an explicit --output path, otherwise prints to stdout.
"""List colours used in an SVG file with frequencies.

Safety: reads local input only, makes no network calls, runs no external
commands, asks for no secrets, and writes only when --output is given.
"""
import argparse, sys
from pathlib import Path
import re
from collections import Counter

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
    found = re.findall(r"#[0-9a-fA-F]{3,8}\b", text)
    found += re.findall(r"\b(?:fill|stroke)\s*[:=]\s*\"?([a-zA-Z]+)", text)
    counts = Counter(c.lower() for c in found)
    return "\n".join("%s\t%d" % kv for kv in counts.most_common()) or "no colours found"

def main():
    p = argparse.ArgumentParser(description='List colours used in an SVG file with frequencies.')
    p.add_argument("input", nargs="?", help="Input file, or omit / use - to read stdin")
    p.add_argument("-o", "--output", help="Write result to this path instead of stdout")
    a = p.parse_args()
    emit(a, transform(read_input(a), a))

if __name__ == "__main__":
    main()
