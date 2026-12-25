#!/usr/bin/env python3
# flac_streaminfo_report.py
# Source: original (written for this reference collection; not collected from an external project)
# Author: ai-agents-complete-reference contributors
# Licence: MIT
# Source URL: none (original work)
# Usage: python3 flac_streaminfo_report.py --help
# Safety: local only; no network, no deletion, no external commands, no secrets;
#         writes only to an explicit --output path, otherwise prints to stdout.
"""Report FLAC stream info: sample rate, channels, bits, duration.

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
    if not data.startswith(b"fLaC"):
        raise SystemExit("error: not a FLAC file")
    pos = 4
    while pos + 4 <= len(data):
        header = data[pos]
        length = int.from_bytes(data[pos+1:pos+4], "big")
        block_type = header & 0x7F
        if block_type == 0 and length >= 18:
            body = data[pos+4:pos+4+length]
            rate = int.from_bytes(body[10:13], "big") >> 4
            channels = ((body[12] >> 1) & 0x07) + 1
            bps = (((body[12] & 1) << 4) | (body[13] >> 4)) + 1
            total = int.from_bytes(body[13:18], "big") & ((1 << 36) - 1)
            duration = total / rate if rate else 0
            return ("sample_rate: %d\nchannels: %d\nbits_per_sample: %d\n"
                    "total_samples: %d\nduration_seconds: %.2f"
                    % (rate, channels, bps, total, duration))
        if header & 0x80:
            break
        pos += 4 + length
    return "no STREAMINFO block found"

def main():
    p = argparse.ArgumentParser(description='Report FLAC stream info: sample rate, channels, bits, duration.')
    p.add_argument("input", nargs="?", help="Input file, or omit / use - to read stdin as bytes")
    p.add_argument("-o", "--output", help="Write result to this path instead of stdout")
    a = p.parse_args()
    data = Path(a.input).read_bytes() if a.input and a.input != "-" else sys.stdin.buffer.read()
    emit(a, transform(data, a))

if __name__ == "__main__":
    main()
