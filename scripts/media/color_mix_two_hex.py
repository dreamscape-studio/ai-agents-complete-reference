#!/usr/bin/env python3
# color_mix_two_hex.py
# Source: original (written for this reference collection; not collected from an external project)
# Author: ai-agents-complete-reference contributors
# Licence: MIT
# Source URL: none (original work)
# Usage: python3 color_mix_two_hex.py --help
# Safety: local only; no network, no deletion, no external commands, no secrets;
#         writes only to an explicit --output path, otherwise prints to stdout.
"""Mix two hex colours by a ratio (0 = first, 1 = second).

Safety: reads local input only, makes no network calls, runs no external
commands, asks for no secrets, and writes only when --output is given.
"""
import argparse, sys
from pathlib import Path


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
    return tuple(int(s[i:i+2], 16) for i in (0, 2, 4))
def run(a):
    if not 0 <= a.ratio <= 1:
        raise SystemExit("error: --ratio must be between 0 and 1")
    c1, c2 = parse_hex(a.first), parse_hex(a.second)
    mixed = tuple(round(x + (y - x) * a.ratio) for x, y in zip(c1, c2))
    return "#%02x%02x%02x" % mixed

def main():
    p = argparse.ArgumentParser(description='Mix two hex colours by a ratio (0 = first, 1 = second).')
    p.add_argument("first", help="First hex colour")
    p.add_argument("second", help="Second hex colour")
    p.add_argument("--ratio", type=float, default=0.5, help="Mix ratio 0-1 (default 0.5)")
    p.add_argument("-o", "--output", help="Write result to this path instead of stdout")
    a = p.parse_args()
    emit(a, run(a))

if __name__ == "__main__":
    main()
