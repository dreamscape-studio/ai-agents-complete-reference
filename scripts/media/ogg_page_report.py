#!/usr/bin/env python3
# ogg_page_report.py
# Source: original (written for this reference collection; not collected from an external project)
# Author: ai-agents-complete-reference contributors
# Licence: MIT
# Source URL: none (original work)
# Usage: python3 ogg_page_report.py --help
# Safety: local only; no network, no deletion, no external commands, no secrets;
#         writes only to an explicit --output path, otherwise prints to stdout.
"""Count Ogg pages and identify the first codec header.

Safety: reads local input only, makes no network calls, runs no external
commands, asks for no secrets, and writes only when --output is given.
"""
import argparse, sys
from pathlib import Path
import struct

def emit(args, out):
    if not out.endswith("\n"):
        out += "\n"
    if getattr(args, "output", None):
        Path(args.output).write_text(out, encoding="utf-8")
    else:
        sys.stdout.write(out)

def transform(data, a):
    pages, pos, codec = 0, 0, "unknown"
    while True:
        idx = data.find(b"OggS", pos)
        if idx < 0 or idx + 27 > len(data):
            break
        pages += 1
        segments = data[idx+26]
        body_start = idx + 27 + segments
        if pages == 1:
            head = data[body_start:body_start+16]
            if head.startswith(b"\x01vorbis"):
                codec = "Vorbis"
            elif head.startswith(b"OpusHead"):
                codec = "Opus"
            elif head.startswith(b"\x7fFLAC"):
                codec = "FLAC in Ogg"
            elif head.startswith(b"\x80theora"):
                codec = "Theora"
        pos = idx + 4
    return "ogg_pages: %d\nfirst_codec: %s\nbytes: %d" % (pages, codec, len(data))

def main():
    p = argparse.ArgumentParser(description='Count Ogg pages and identify the first codec header.')
    p.add_argument("input", nargs="?", help="Input file, or omit / use - to read stdin as bytes")
    p.add_argument("-o", "--output", help="Write result to this path instead of stdout")
    a = p.parse_args()
    data = Path(a.input).read_bytes() if a.input and a.input != "-" else sys.stdin.buffer.read()
    emit(a, transform(data, a))

if __name__ == "__main__":
    main()
