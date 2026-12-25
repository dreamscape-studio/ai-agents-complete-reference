#!/usr/bin/env python3
# font_table_list.py
# Source: original (written for this reference collection; not collected from an external project)
# Author: ai-agents-complete-reference contributors
# Licence: MIT
# Source URL: none (original work)
# Usage: python3 font_table_list.py --help
# Safety: local only; no network, no deletion, no external commands, no secrets;
#         writes only to an explicit --output path, otherwise prints to stdout.
"""List tables inside a TrueType/OpenType font file.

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
    if len(data) < 12:
        raise SystemExit("error: file too small for a font")
    flavor = data[:4]
    if flavor not in (b"\x00\x01\x00\x00", b"OTTO", b"true", b"ttcf"):
        raise SystemExit("error: not a TTF/OTF font (flavour %r)" % flavor)
    if flavor == b"ttcf":
        count = struct.unpack(">I", data[8:12])[0]
        return "font collection with %d fonts" % count
    num_tables = struct.unpack(">H", data[4:6])[0]
    lines = ["flavour: %s" % ("OpenType/CFF" if flavor == b"OTTO" else "TrueType"),
             "tables: %d" % num_tables]
    for i in range(num_tables):
        off = 12 + i * 16
        if off + 16 > len(data):
            break
        tag = data[off:off+4].decode("ascii", "replace")
        length = struct.unpack(">I", data[off+12:off+16])[0]
        lines.append("%s  %d bytes" % (tag, length))
    return "\n".join(lines)

def main():
    p = argparse.ArgumentParser(description='List tables inside a TrueType/OpenType font file.')
    p.add_argument("input", nargs="?", help="Input file, or omit / use - to read stdin as bytes")
    p.add_argument("-o", "--output", help="Write result to this path instead of stdout")
    a = p.parse_args()
    data = Path(a.input).read_bytes() if a.input and a.input != "-" else sys.stdin.buffer.read()
    emit(a, transform(data, a))

if __name__ == "__main__":
    main()
