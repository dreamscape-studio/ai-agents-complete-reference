#!/usr/bin/env python3
# png_info.py
# Source: original (written for this reference collection; not collected from an external project)
# Author: ai-agents-complete-reference contributors
# Licence: MIT
# Source URL: none (original work)
# Usage: python3 png_info.py --help
# Safety: local only; no network, no deletion, no external commands, no secrets;
#         writes only to an explicit --output path, otherwise prints to stdout.
"""Report PNG dimensions, bit depth, colour type and chunk list.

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

COLOR = {0: "grayscale", 2: "RGB", 3: "palette", 4: "grayscale+alpha", 6: "RGBA"}
def transform(data, a):
    if not data.startswith(b"\x89PNG\r\n\x1a\n"):
        raise SystemExit("error: not a PNG file")
    pos, chunks, info = 8, [], []
    while pos + 8 <= len(data):
        length = struct.unpack(">I", data[pos:pos+4])[0]
        ctype = data[pos+4:pos+8].decode("ascii", "replace")
        chunks.append(ctype)
        if ctype == "IHDR" and length >= 13:
            w, h, depth, color = struct.unpack(">IIBB", data[pos+8:pos+18])
            info = ["width: %d" % w, "height: %d" % h, "bit_depth: %d" % depth,
                    "color_type: %s" % COLOR.get(color, color)]
        pos += 12 + length
        if ctype == "IEND":
            break
    return "\n".join(info + ["chunks: " + ", ".join(chunks)])

def main():
    p = argparse.ArgumentParser(description='Report PNG dimensions, bit depth, colour type and chunk list.')
    p.add_argument("input", nargs="?", help="Input file, or omit / use - to read stdin as bytes")
    p.add_argument("-o", "--output", help="Write result to this path instead of stdout")
    a = p.parse_args()
    data = Path(a.input).read_bytes() if a.input and a.input != "-" else sys.stdin.buffer.read()
    emit(a, transform(data, a))

if __name__ == "__main__":
    main()
