#!/usr/bin/env python3
# mp3_id3_frame_report.py
# Source: original (written for this reference collection; not collected from an external project)
# Author: ai-agents-complete-reference contributors
# Licence: MIT
# Source URL: none (original work)
# Usage: python3 mp3_id3_frame_report.py --help
# Safety: local only; no network, no deletion, no external commands, no secrets;
#         writes only to an explicit --output path, otherwise prints to stdout.
"""List ID3v2 frames in an MP3 file (frame IDs and sizes).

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
    if not data.startswith(b"ID3"):
        return "no ID3v2 tag at start of file"
    major, flags = data[3], data[5]
    size = sum((b & 0x7F) << (7 * (3 - i)) for i, b in enumerate(data[6:10]))
    lines = ["id3_version: 2.%d\ntag_size: %d bytes" % (major, size)]
    pos, end = 10, min(10 + size, len(data))
    while pos + 10 <= end:
        fid = data[pos:pos+4].decode("ascii", "replace")
        if not fid.strip("\x00") or not fid[0].isalnum():
            break
        fsize = struct.unpack(">I", data[pos+4:pos+8])[0]
        if major == 4:
            fsize = sum((b & 0x7F) << (7 * (3 - i)) for i, b in enumerate(data[pos+4:pos+8]))
        lines.append("frame %s: %d bytes" % (fid, fsize))
        pos += 10 + fsize
    return "\n".join(lines)

def main():
    p = argparse.ArgumentParser(description='List ID3v2 frames in an MP3 file (frame IDs and sizes).')
    p.add_argument("input", nargs="?", help="Input file, or omit / use - to read stdin as bytes")
    p.add_argument("-o", "--output", help="Write result to this path instead of stdout")
    a = p.parse_args()
    data = Path(a.input).read_bytes() if a.input and a.input != "-" else sys.stdin.buffer.read()
    emit(a, transform(data, a))

if __name__ == "__main__":
    main()
