#!/usr/bin/env python3
# unicode_codepoints_report.py
# Source: original (written for this reference collection; not collected from an external project)
# Author: ai-agents-complete-reference contributors
# Licence: MIT
# Source URL: none (original work)
# Usage: python3 unicode_codepoints_report.py --help
# Safety: local only; no network, no deletion, no external commands, no secrets;
#         writes only to an explicit --output path, otherwise prints to stdout.
"""List each distinct character in text with its Unicode code point and name.

Safety: reads local input only, makes no network calls, runs no external
commands, asks for no secrets, and writes only when --output is given.
"""
import argparse, sys
from pathlib import Path
import unicodedata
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
    counts = Counter(text)
    lines = []
    for ch, count in sorted(counts.items(), key=lambda kv: ord(kv[0])):
        label = repr(ch) if ch.isspace() else ch
        lines.append("U+%04X  %s  x%d  %s" % (ord(ch), label, count,
                                              unicodedata.name(ch, "(unnamed)")))
    return "\n".join(lines)

def main():
    p = argparse.ArgumentParser(description='List each distinct character in text with its Unicode code point and name.')
    p.add_argument("input", nargs="?", help="Input file, or omit / use - to read stdin")
    p.add_argument("-o", "--output", help="Write result to this path instead of stdout")
    a = p.parse_args()
    emit(a, transform(read_input(a), a))

if __name__ == "__main__":
    main()
