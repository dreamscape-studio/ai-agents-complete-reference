#!/usr/bin/env python3
# ppm_image_stats.py
# Source: original (written for this reference collection; not collected from an external project)
# Author: ai-agents-complete-reference contributors
# Licence: MIT
# Source URL: none (original work)
# Usage: python3 ppm_image_stats.py --help
# Safety: local only; no network, no deletion, no external commands, no secrets;
#         writes only to an explicit --output path, otherwise prints to stdout.
"""Report dimensions and average colour of a PPM image (P3 or P6).

Safety: reads local input only, makes no network calls, runs no external
commands, asks for no secrets, and writes only when --output is given.
"""
import argparse, sys
from pathlib import Path
import re

def emit(args, out):
    if not out.endswith("\n"):
        out += "\n"
    if getattr(args, "output", None):
        Path(args.output).write_text(out, encoding="utf-8")
    else:
        sys.stdout.write(out)

def parse(data):
    tokens, pos = [], 0
    while len(tokens) < 4:
        while pos < len(data) and chr(data[pos]).isspace():
            pos += 1
        if data[pos:pos+1] == b"#":
            while pos < len(data) and data[pos] != 10:
                pos += 1
            continue
        start = pos
        while pos < len(data) and not chr(data[pos]).isspace():
            pos += 1
        tokens.append(data[start:pos].decode())
    pos += 1
    return tokens, pos
def transform(data, a):
    tokens, pos = parse(data)
    magic, w, h, maxval = tokens[0], int(tokens[1]), int(tokens[2]), int(tokens[3])
    if magic == "P6":
        raw = data[pos:pos + w * h * 3]
        vals = list(raw)
    elif magic == "P3":
        vals = [int(x) for x in re.findall(rb"\d+", data[pos:])][:w * h * 3]
    else:
        raise SystemExit("error: expected P3 or P6 PPM")
    if len(vals) < 3:
        raise SystemExit("error: no pixel data")
    avg = [sum(vals[i::3]) / len(vals[i::3]) for i in range(3)]
    scale = 255 / maxval if maxval else 1
    return ("format: %s\nwidth: %d\nheight: %d\nmax_value: %d\naverage_rgb: %d, %d, %d"
            % (magic, w, h, maxval, avg[0] * scale, avg[1] * scale, avg[2] * scale))

def main():
    p = argparse.ArgumentParser(description='Report dimensions and average colour of a PPM image (P3 or P6).')
    p.add_argument("input", nargs="?", help="Input file, or omit / use - to read stdin as bytes")
    p.add_argument("-o", "--output", help="Write result to this path instead of stdout")
    a = p.parse_args()
    data = Path(a.input).read_bytes() if a.input and a.input != "-" else sys.stdin.buffer.read()
    emit(a, transform(data, a))

if __name__ == "__main__":
    main()
