#!/usr/bin/env python3
# gradient_css_generator.py
# Source: original (written for this reference collection; not collected from an external project)
# Author: ai-agents-complete-reference contributors
# Licence: MIT
# Source URL: none (original work)
# Usage: python3 gradient_css_generator.py --help
# Safety: local only; no network, no deletion, no external commands, no secrets;
#         writes only to an explicit --output path, otherwise prints to stdout.
"""Generate CSS linear-gradient stops between two colours.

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
    if a.steps < 2:
        raise SystemExit("error: --steps must be at least 2")
    c1, c2 = parse_hex(a.start), parse_hex(a.end)
    stops = []
    for i in range(a.steps):
        t = i / (a.steps - 1)
        rgb = tuple(round(x + (y - x) * t) for x, y in zip(c1, c2))
        stops.append("#%02x%02x%02x %.0f%%" % (rgb + (t * 100,)))
    return "background: linear-gradient(%ddeg, %s);" % (a.angle, ", ".join(stops))

def main():
    p = argparse.ArgumentParser(description='Generate CSS linear-gradient stops between two colours.')
    p.add_argument("start", help="Start hex colour")
    p.add_argument("end", help="End hex colour")
    p.add_argument("--steps", type=int, default=5, help="Number of stops (default 5)")
    p.add_argument("--angle", type=int, default=90, help="Angle in degrees (default 90)")
    p.add_argument("-o", "--output", help="Write result to this path instead of stdout")
    a = p.parse_args()
    emit(a, run(a))

if __name__ == "__main__":
    main()
