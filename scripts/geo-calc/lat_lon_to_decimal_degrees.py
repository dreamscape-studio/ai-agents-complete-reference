#!/usr/bin/env python3
# lat_lon_to_decimal_degrees.py
# Source: original (written for this reference collection; not collected from an external project)
# Author: ai-agents-complete-reference contributors
# Licence: MIT
# Source URL: none (original work)
# Usage: python3 lat_lon_to_decimal_degrees.py --help
# Safety: local only; no network, no deletion, no external commands, no secrets;
#         writes only to an explicit --output path, otherwise prints to stdout.
"""Convert degrees/minutes/seconds to decimal degrees.

Safety: reads local input only, makes no network calls, runs no external
commands, asks for no secrets, and writes only when --output is given.
All arguments have demo defaults, so running with no arguments works.
"""
import argparse, math, sys
from pathlib import Path


def emit(args, out):
    if not out.endswith("\n"):
        out += "\n"
    if getattr(args, "output", None):
        Path(args.output).write_text(out, encoding="utf-8")
    else:
        sys.stdout.write(out)

def run(a):
    dec=(abs(a.degrees)+a.minutes/60+a.seconds/3600)*(1 if a.hemisphere_sign>=0 else -1)
    return f"decimal degrees={dec:.6f}"

def main():
    p = argparse.ArgumentParser(description='Convert degrees/minutes/seconds to decimal degrees.')
    p.add_argument("--degrees", type=float, default=30, help='Degrees')
    p.add_argument("--minutes", type=float, default=2, help='Minutes')
    p.add_argument("--seconds", type=float, default=40, help='Seconds')
    p.add_argument("--hemisphere-sign", type=float, default=1, help='1 for N/E, -1 for S/W')
    p.add_argument("-o", "--output", help="Write result to this path instead of stdout")
    a = p.parse_args()
    emit(a, run(a))

if __name__ == "__main__":
    main()
