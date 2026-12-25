#!/usr/bin/env python3
# color_hex_to_rgb.py
# Source: original (written for this reference collection; not collected from an external project)
# Author: ai-agents-complete-reference contributors
# Licence: MIT
# Source URL: none (original work)
# Usage: python3 color_hex_to_rgb.py --help
# Safety: local only; no network, no deletion, no external commands, no secrets;
#         writes only to an explicit --output path, otherwise prints to stdout.
"""Convert a hex colour such as #3a7bd5 to RGB/HSL values.

Safety: reads local input only, makes no network calls, runs no external
commands, asks for no secrets, and writes only when --output is given.
"""
import argparse, sys
from pathlib import Path
import colorsys

def emit(args, out):
    if not out.endswith("\n"):
        out += "\n"
    if getattr(args, "output", None):
        Path(args.output).write_text(out, encoding="utf-8")
    else:
        sys.stdout.write(out)

def parse_hex(s):
    s = s.strip().lstrip("#")
    if len(s) == 3:
        s = "".join(c * 2 for c in s)
    if len(s) != 6:
        raise SystemExit("error: expected #rgb or #rrggbb")
    try:
        return tuple(int(s[i:i+2], 16) for i in (0, 2, 4))
    except ValueError:
        raise SystemExit("error: not a hex colour: %r" % s)
def run(a):
    r, g, b = parse_hex(a.color)
    h, l, sat = colorsys.rgb_to_hls(r / 255, g / 255, b / 255)
    return ("hex: #%02x%02x%02x\nrgb: %d, %d, %d\nhsl: %.0f, %.0f%%, %.0f%%"
            % (r, g, b, r, g, b, h * 360, sat * 100, l * 100))

def main():
    p = argparse.ArgumentParser(description='Convert a hex colour such as #3a7bd5 to RGB/HSL values.')
    p.add_argument("color", help="Hex colour, e.g. #3a7bd5 or #abc")
    p.add_argument("-o", "--output", help="Write result to this path instead of stdout")
    a = p.parse_args()
    emit(a, run(a))

if __name__ == "__main__":
    main()
