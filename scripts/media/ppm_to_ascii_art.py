#!/usr/bin/env python3
# ppm_to_ascii_art.py
# Source: original (written for this reference collection; not collected from an external project)
# Author: ai-agents-complete-reference contributors
# Licence: MIT
# Source URL: none (original work)
# Usage: python3 ppm_to_ascii_art.py --help
# Safety: local only; no network, no deletion, no external commands, no secrets;
#         writes only to an explicit --output path, otherwise prints to stdout.
"""Render a PPM image (P3/P6) as ASCII art.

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

RAMP = " .:-=+*#%@"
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
    return tokens, pos + 1
def transform(data, a):
    tokens, pos = parse(data)
    magic, w, h, maxval = tokens[0], int(tokens[1]), int(tokens[2]), int(tokens[3])
    if magic == "P6":
        vals = list(data[pos:pos + w * h * 3])
    elif magic == "P3":
        vals = [int(x) for x in re.findall(rb"\d+", data[pos:])][:w * h * 3]
    else:
        raise SystemExit("error: expected P3 or P6 PPM")
    out_w = max(min(a.width, w), 1)
    out_h = max(int(h * out_w / w * 0.5), 1)
    lines = []
    for oy in range(out_h):
        row = ""
        for ox in range(out_w):
            x, y = ox * w // out_w, oy * h // out_h
            i = (y * w + x) * 3
            lum = sum(vals[i:i+3]) / 3 / maxval if i + 2 < len(vals) else 0
            row += RAMP[min(int(lum * len(RAMP)), len(RAMP) - 1)]
        lines.append(row)
    return "\n".join(lines)

def main():
    p = argparse.ArgumentParser(description='Render a PPM image (P3/P6) as ASCII art.')
    p.add_argument("input", nargs="?", help="Input file, or omit / use - to read stdin as bytes")
    p.add_argument("--width", type=int, default=60, help="Output width in characters (default 60)")
    p.add_argument("-o", "--output", help="Write result to this path instead of stdout")
    a = p.parse_args()
    data = Path(a.input).read_bytes() if a.input and a.input != "-" else sys.stdin.buffer.read()
    emit(a, transform(data, a))

if __name__ == "__main__":
    main()
