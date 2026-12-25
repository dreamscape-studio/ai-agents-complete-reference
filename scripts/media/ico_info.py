#!/usr/bin/env python3
# ico_info.py
# Source: original (written for this reference collection; not collected from an external project)
# Author: ai-agents-complete-reference contributors
# Licence: MIT
# Source URL: none (original work)
# Usage: python3 ico_info.py --help
# Safety: local only; no network, no deletion, no external commands, no secrets;
#         writes only to an explicit --output path, otherwise prints to stdout.
"""List icon entries (sizes and bit depths) in an ICO file.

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
    if len(data) < 6:
        raise SystemExit("error: file too small for ICO")
    reserved, kind, count = struct.unpack("<HHH", data[:6])
    if reserved != 0 or kind not in (1, 2):
        raise SystemExit("error: not an ICO/CUR file")
    lines = ["type: %s" % ("icon" if kind == 1 else "cursor"), "entries: %d" % count]
    for i in range(count):
        off = 6 + i * 16
        if off + 16 > len(data):
            break
        w, h = data[off] or 256, data[off+1] or 256
        planes, bpp, size = struct.unpack("<HHI", data[off+4:off+12])
        lines.append("%dx%d  %d bpp  %d bytes" % (w, h, bpp, size))
    return "\n".join(lines)

def main():
    p = argparse.ArgumentParser(description='List icon entries (sizes and bit depths) in an ICO file.')
    p.add_argument("input", nargs="?", help="Input file, or omit / use - to read stdin as bytes")
    p.add_argument("-o", "--output", help="Write result to this path instead of stdout")
    a = p.parse_args()
    data = Path(a.input).read_bytes() if a.input and a.input != "-" else sys.stdin.buffer.read()
    emit(a, transform(data, a))

if __name__ == "__main__":
    main()
