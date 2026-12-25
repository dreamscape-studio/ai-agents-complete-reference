#!/usr/bin/env python3
# vtt_to_srt.py
# Source: original (written for this reference collection; not collected from an external project)
# Author: ai-agents-complete-reference contributors
# Licence: MIT
# Source URL: none (original work)
# Usage: python3 vtt_to_srt.py --help
# Safety: local only; no network, no deletion, no external commands, no secrets;
#         writes only to an explicit --output path, otherwise prints to stdout.
"""Convert WebVTT subtitles to SRT format.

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
    text = re.sub(r"^WEBVTT.*\n", "", text.strip(), count=1)
    blocks = [b for b in re.split(r"\n\s*\n", text) if "-->" in b]
    out = []
    for i, block in enumerate(blocks, 1):
        lines = block.splitlines()
        timing = next(ln for ln in lines if "-->" in ln)
        timing = timing.replace(".", ",")
        timing = re.sub(r"(^|\s)(\d{2}:\d{2},\d{3})", r"\g<1>00:\2", timing)
        body = [ln for ln in lines if "-->" not in ln and not ln.strip().isdigit()]
        out.append("%d\n%s\n%s" % (i, timing.strip(), "\n".join(body)))
    return "\n\n".join(out)

def main():
    p = argparse.ArgumentParser(description='Convert WebVTT subtitles to SRT format.')
    p.add_argument("input", nargs="?", help="Input file, or omit / use - to read stdin")
    p.add_argument("-o", "--output", help="Write result to this path instead of stdout")
    a = p.parse_args()
    emit(a, transform(read_input(a), a))

if __name__ == "__main__":
    main()
