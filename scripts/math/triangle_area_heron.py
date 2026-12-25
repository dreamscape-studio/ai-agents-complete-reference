#!/usr/bin/env python3
# triangle_area_heron.py
# Source: original (written for this reference collection; not collected from an external project)
# Author: ai-agents-complete-reference contributors
# Licence: MIT
# Source URL: none (original work)
# Usage: python3 triangle_area_heron.py --help
# Safety: local only; no network, no deletion, no external commands, no secrets;
#         writes only to an explicit --output path, otherwise prints to stdout.
"""Area and perimeter of a triangle from its three sides (Heron).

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

def run(a):
    x, y, z = a.a, a.b, a.c
    if min(x, y, z) <= 0 or x + y <= z or x + z <= y or y + z <= x:
        raise SystemExit("error: sides do not form a triangle")
    s = (x + y + z) / 2
    area = math.sqrt(s * (s - x) * (s - y) * (s - z))
    return "perimeter: %.4f\narea: %.4f" % (x + y + z, area)

def main():
    p = argparse.ArgumentParser(description='Area and perimeter of a triangle from its three sides (Heron).')
    p.add_argument("a", type=float, help="Side a")
    p.add_argument("b", type=float, help="Side b")
    p.add_argument("c", type=float, help="Side c")
    p.add_argument("-o", "--output", help="Write result to this path instead of stdout")
    a = p.parse_args()
    emit(a, run(a))

if __name__ == "__main__":
    main()
