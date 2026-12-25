#!/usr/bin/env python3
# gif_info.py
# Source: original (written for this reference collection; not collected from an external project)
# Author: ai-agents-complete-reference contributors
# Licence: MIT
# Source URL: none (original work)
# Usage: python3 gif_info.py --help
# Safety: local only; no network, no deletion, no external commands, no secrets;
#         writes only to an explicit --output path, otherwise prints to stdout.
"""Report GIF version, canvas size and colour table details.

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
    if data[:6] not in (b"GIF87a", b"GIF89a"):
        raise SystemExit("error: not a GIF file")
    w, h, packed = struct.unpack("<HHB", data[6:11])
    gct = 2 ** ((packed & 0x07) + 1) if packed & 0x80 else 0
    return ("version: %s\nwidth: %d\nheight: %d\nglobal_color_table_entries: %d\nbytes: %d"
            % (data[:6].decode(), w, h, gct, len(data)))

def main():
    p = argparse.ArgumentParser(description='Report GIF version, canvas size and colour table details.')
    p.add_argument("input", nargs="?", help="Input file, or omit / use - to read stdin as bytes")
    p.add_argument("-o", "--output", help="Write result to this path instead of stdout")
    a = p.parse_args()
    data = Path(a.input).read_bytes() if a.input and a.input != "-" else sys.stdin.buffer.read()
    emit(a, transform(data, a))

if __name__ == "__main__":
    main()
