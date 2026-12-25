#!/usr/bin/env python3
# nearest_named_color.py
# Source: original (written for this reference collection; not collected from an external project)
# Author: ai-agents-complete-reference contributors
# Licence: MIT
# Source URL: none (original work)
# Usage: python3 nearest_named_color.py --help
# Safety: local only; no network, no deletion, no external commands, no secrets;
#         writes only to an explicit --output path, otherwise prints to stdout.
"""Find the nearest basic named colour to a hex colour.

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

NAMED = {"black": (0,0,0), "white": (255,255,255), "red": (255,0,0), "green": (0,128,0),
         "lime": (0,255,0), "blue": (0,0,255), "navy": (0,0,128), "yellow": (255,255,0),
         "orange": (255,165,0), "purple": (128,0,128), "pink": (255,192,203),
         "brown": (165,42,42), "gray": (128,128,128), "silver": (192,192,192),
         "teal": (0,128,128), "cyan": (0,255,255), "magenta": (255,0,255),
         "olive": (128,128,0), "maroon": (128,0,0), "gold": (255,215,0)}
def run(a):
    s = a.color.strip().lstrip("#")
    if len(s) == 3:
        s = "".join(c * 2 for c in s)
    if len(s) != 6:
        raise SystemExit("error: expected #rgb or #rrggbb")
    rgb = tuple(int(s[i:i+2], 16) for i in (0, 2, 4))
    best = min(NAMED.items(), key=lambda kv: math.dist(rgb, kv[1]))
    return "nearest named colour: %s (distance %.1f)" % (best[0], math.dist(rgb, best[1]))

def main():
    p = argparse.ArgumentParser(description='Find the nearest basic named colour to a hex colour.')
    p.add_argument("color", help="Hex colour, e.g. #3a7bd5")
    p.add_argument("-o", "--output", help="Write result to this path instead of stdout")
    a = p.parse_args()
    emit(a, run(a))

if __name__ == "__main__":
    main()
