#!/usr/bin/env python3
# subtitle_overlap_check.py
# Source: original (written for this reference collection; not collected from an external project)
# Author: ai-agents-complete-reference contributors
# Licence: MIT
# Source URL: none (original work)
# Usage: python3 subtitle_overlap_check.py --help
# Safety: local only; no network, no deletion, no external commands, no secrets;
#         writes only to an explicit --output path, otherwise prints to stdout.
"""Check SRT cues for overlaps and large gaps.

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

def to_seconds(ts):
    h, m, rest = ts.split(":")
    s, ms = rest.split(",")
    return int(h) * 3600 + int(m) * 60 + int(s) + int(ms) / 1000
def transform(text, a):
    spans = [(to_seconds(s), to_seconds(e)) for s, e in
             re.findall(r"(\d{2}:\d{2}:\d{2},\d{3})\s*-->\s*(\d{2}:\d{2}:\d{2},\d{3})", text)]
    out = []
    for i in range(1, len(spans)):
        gap = spans[i][0] - spans[i-1][1]
        if gap < 0:
            out.append("cue %d overlaps previous by %.2fs" % (i + 1, -gap))
        elif gap > a.gap:
            out.append("cue %d starts after a %.2fs gap" % (i + 1, gap))
    return "\n".join(out) or "no overlaps or large gaps"

def main():
    p = argparse.ArgumentParser(description='Check SRT cues for overlaps and large gaps.')
    p.add_argument("input", nargs="?", help="Input file, or omit / use - to read stdin")
    p.add_argument("--gap", type=float, default=5.0, help="Gap seconds to flag (default 5)")
    p.add_argument("-o", "--output", help="Write result to this path instead of stdout")
    a = p.parse_args()
    emit(a, transform(read_input(a), a))

if __name__ == "__main__":
    main()
