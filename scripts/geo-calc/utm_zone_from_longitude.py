#!/usr/bin/env python3
# utm_zone_from_longitude.py
# Source: original (written for this reference collection; not collected from an external project)
# Author: ai-agents-complete-reference contributors
# Licence: MIT
# Source URL: none (original work)
# Usage: python3 utm_zone_from_longitude.py --help
# Safety: local only; no network, no deletion, no external commands, no secrets;
#         writes only to an explicit --output path, otherwise prints to stdout.
"""Find UTM zone and central meridian from longitude.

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
    lon=((a.longitude+180)%360)-180; zone=int((lon+180)//6)+1; central=-183+zone*6
    return f"longitude {lon:g} -> UTM zone {zone}, central meridian {central} degrees"

def main():
    p = argparse.ArgumentParser(description='Find UTM zone and central meridian from longitude.')
    p.add_argument("--longitude", type=float, default=31.2357, help='Longitude -180..180')
    p.add_argument("-o", "--output", help="Write result to this path instead of stdout")
    a = p.parse_args()
    emit(a, run(a))

if __name__ == "__main__":
    main()
