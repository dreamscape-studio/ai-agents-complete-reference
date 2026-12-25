#!/usr/bin/env python3
# jpeg_info.py
# Source: original (written for this reference collection; not collected from an external project)
# Author: ai-agents-complete-reference contributors
# Licence: MIT
# Source URL: none (original work)
# Usage: python3 jpeg_info.py --help
# Safety: local only; no network, no deletion, no external commands, no secrets;
#         writes only to an explicit --output path, otherwise prints to stdout.
"""Report JPEG dimensions, components and marker segments.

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

SOF = {0xC0, 0xC1, 0xC2}
NAMES = {0xD8: "SOI", 0xD9: "EOI", 0xDA: "SOS", 0xDB: "DQT", 0xC4: "DHT",
         0xE0: "APP0/JFIF", 0xE1: "APP1/EXIF", 0xFE: "COM"}
def transform(data, a):
    if not data.startswith(b"\xff\xd8"):
        raise SystemExit("error: not a JPEG file")
    pos, markers, info = 2, ["SOI"], []
    while pos + 4 <= len(data):
        if data[pos] != 0xFF:
            break
        marker = data[pos+1]
        if marker == 0xDA:
            markers.append("SOS (image data follows)"); break
        length = struct.unpack(">H", data[pos+2:pos+4])[0]
        markers.append(NAMES.get(marker, "0x%02X" % marker))
        if marker in SOF and length >= 8:
            depth, h, w, comps = struct.unpack(">BHHB", data[pos+4:pos+10])
            info = ["width: %d" % w, "height: %d" % h, "bit_depth: %d" % depth,
                    "components: %d" % comps, "progressive: %s" % ("yes" if marker == 0xC2 else "no")]
        pos += 2 + length
    return "\n".join(info + ["markers: " + ", ".join(markers)])

def main():
    p = argparse.ArgumentParser(description='Report JPEG dimensions, components and marker segments.')
    p.add_argument("input", nargs="?", help="Input file, or omit / use - to read stdin as bytes")
    p.add_argument("-o", "--output", help="Write result to this path instead of stdout")
    a = p.parse_args()
    data = Path(a.input).read_bytes() if a.input and a.input != "-" else sys.stdin.buffer.read()
    emit(a, transform(data, a))

if __name__ == "__main__":
    main()
