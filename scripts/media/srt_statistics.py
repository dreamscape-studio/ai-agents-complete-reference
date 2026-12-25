#!/usr/bin/env python3
# srt_statistics.py
# Source: original (written for this reference collection; not collected from an external project)
# Author: ai-agents-complete-reference contributors
# Licence: MIT
# Source URL: none (original work)
# Usage: python3 srt_statistics.py --help
# Safety: local only; no network, no deletion, no external commands, no secrets;
#         writes only to an explicit --output path, otherwise prints to stdout.
"""Statistics for an SRT file: cues, duration, words, reading speed.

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
    spans = re.findall(r"(\d{2}:\d{2}:\d{2},\d{3})\s*-->\s*(\d{2}:\d{2}:\d{2},\d{3})", text)
    words = len(re.findall(r"\S+", re.sub(r"\d+\s*\n|-->.*", "", text)))
    duration = to_seconds(spans[-1][1]) if spans else 0
    speech = sum(to_seconds(e) - to_seconds(s) for s, e in spans)
    wpm = words / (speech / 60) if speech else 0
    return ("cues: %d\nduration_seconds: %.1f\nspeech_seconds: %.1f\nwords: %d\nwords_per_minute: %.0f"
            % (len(spans), duration, speech, words, wpm))

def main():
    p = argparse.ArgumentParser(description='Statistics for an SRT file: cues, duration, words, reading speed.')
    p.add_argument("input", nargs="?", help="Input file, or omit / use - to read stdin")
    p.add_argument("-o", "--output", help="Write result to this path instead of stdout")
    a = p.parse_args()
    emit(a, transform(read_input(a), a))

if __name__ == "__main__":
    main()
