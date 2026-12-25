#!/usr/bin/env python3
# midi_header_report.py
# Source: original (written for this reference collection; not collected from an external project)
# Author: ai-agents-complete-reference contributors
# Licence: MIT
# Source URL: none (original work)
# Usage: python3 midi_header_report.py --help
# Safety: local only; no network, no deletion, no external commands, no secrets;
#         writes only to an explicit --output path, otherwise prints to stdout.
"""Report MIDI format, track count and time division.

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
    if not data.startswith(b"MThd") or len(data) < 14:
        raise SystemExit("error: not a MIDI file")
    fmt, tracks, division = struct.unpack(">HHH", data[8:14])
    if division & 0x8000:
        timing = "SMPTE %d fps" % (256 - (division >> 8))
    else:
        timing = "%d ticks per quarter note" % division
    return "format: %d\ntracks: %d\ndivision: %s" % (fmt, tracks, timing)

def main():
    p = argparse.ArgumentParser(description='Report MIDI format, track count and time division.')
    p.add_argument("input", nargs="?", help="Input file, or omit / use - to read stdin as bytes")
    p.add_argument("-o", "--output", help="Write result to this path instead of stdout")
    a = p.parse_args()
    data = Path(a.input).read_bytes() if a.input and a.input != "-" else sys.stdin.buffer.read()
    emit(a, transform(data, a))

if __name__ == "__main__":
    main()
