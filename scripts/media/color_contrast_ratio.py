#!/usr/bin/env python3
# color_contrast_ratio.py
# Source: original (written for this reference collection; not collected from an external project)
# Author: ai-agents-complete-reference contributors
# Licence: MIT
# Source URL: none (original work)
# Usage: python3 color_contrast_ratio.py --help
# Safety: local only; no network, no deletion, no external commands, no secrets;
#         writes only to an explicit --output path, otherwise prints to stdout.
"""WCAG contrast ratio between two hex colours.

Safety: reads local input only, makes no network calls, runs no external
commands, asks for no secrets, and writes only when --output is given.
"""
import argparse, sys
from pathlib import Path
import math

def emit(args, out):
    if not out.endswith("\n"):
        out += "\n"
    if getattr(args, "output", None):
        Path(args.output).write_text(out, encoding="utf-8")
    else:
        sys.stdout.write(out)

def luminance(hexcolor):
    s = hexcolor.strip().lstrip("#")
    if len(s) == 3:
        s = "".join(c * 2 for c in s)
    if len(s) != 6:
        raise SystemExit("error: expected #rgb or #rrggbb, got %r" % hexcolor)
    channels = []
    for i in (0, 2, 4):
        c = int(s[i:i+2], 16) / 255.0
        channels.append(c / 12.92 if c <= 0.03928 else ((c + 0.055) / 1.055) ** 2.4)
    return 0.2126 * channels[0] + 0.7152 * channels[1] + 0.0722 * channels[2]
def run(a):
    l1, l2 = luminance(a.foreground), luminance(a.background)
    hi, lo = max(l1, l2), min(l1, l2)
    ratio = (hi + 0.05) / (lo + 0.05)
    verdict = "passes AA normal text" if ratio >= 4.5 else \
              "passes AA large text only" if ratio >= 3 else "fails WCAG AA"
    return "contrast_ratio: %.2f:1\nverdict: %s" % (ratio, verdict)

def main():
    p = argparse.ArgumentParser(description='WCAG contrast ratio between two hex colours.')
    p.add_argument("foreground", help="Foreground hex colour, e.g. #111111")
    p.add_argument("background", help="Background hex colour, e.g. #ffffff")
    p.add_argument("-o", "--output", help="Write result to this path instead of stdout")
    a = p.parse_args()
    emit(a, run(a))

if __name__ == "__main__":
    main()
