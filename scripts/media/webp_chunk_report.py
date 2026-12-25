#!/usr/bin/env python3
# webp_chunk_report.py
# Source: original (written for this reference collection; not collected from an external project)
# Author: ai-agents-complete-reference contributors
# Licence: MIT
# Source URL: none (original work)
# Usage: python3 webp_chunk_report.py --help
# Safety: local only; no network, no deletion, no external commands, no secrets;
#         writes only to an explicit --output path, otherwise prints to stdout.
"""List RIFF/WebP chunks and report the canvas size when present.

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
    if data[:4] != b"RIFF" or data[8:12] != b"WEBP":
        raise SystemExit("error: not a WebP file")
    pos, lines = 12, []
    while pos + 8 <= len(data):
        ctype = data[pos:pos+4].decode("ascii", "replace")
        length = struct.unpack("<I", data[pos+4:pos+8])[0]
        lines.append("chunk %s: %d bytes" % (ctype, length))
        if ctype == "VP8X" and length >= 10:
            w = int.from_bytes(data[pos+12:pos+15], "little") + 1
            h = int.from_bytes(data[pos+15:pos+18], "little") + 1
            lines.append("canvas: %dx%d" % (w, h))
        pos += 8 + length + (length % 2)
    return "\n".join(lines)

def main():
    p = argparse.ArgumentParser(description='List RIFF/WebP chunks and report the canvas size when present.')
    p.add_argument("input", nargs="?", help="Input file, or omit / use - to read stdin as bytes")
    p.add_argument("-o", "--output", help="Write result to this path instead of stdout")
    a = p.parse_args()
    data = Path(a.input).read_bytes() if a.input and a.input != "-" else sys.stdin.buffer.read()
    emit(a, transform(data, a))

if __name__ == "__main__":
    main()
