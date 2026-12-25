#!/usr/bin/env python3
# midpoint_coordinates_geo.py
# Source: original (written for this reference collection; not collected from an external project)
# Author: ai-agents-complete-reference contributors
# Licence: MIT
# Source URL: none (original work)
# Usage: python3 midpoint_coordinates_geo.py --help
# Safety: local only; no network, no deletion, no external commands, no secrets;
#         writes only to an explicit --output path, otherwise prints to stdout.
"""Geographic midpoint of two coordinates.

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
    p1,p2=math.radians(a.lat1),math.radians(a.lat2); dl=math.radians(a.lon2-a.lon1)
    bx=math.cos(p2)*math.cos(dl); by=math.cos(p2)*math.sin(dl)
    pm=math.atan2(math.sin(p1)+math.sin(p2),math.sqrt((math.cos(p1)+bx)**2+by**2))
    lm=math.radians(a.lon1)+math.atan2(by,math.cos(p1)+bx)
    return f"midpoint lat={math.degrees(pm):.6f}, lon={((math.degrees(lm)+540)%360)-180:.6f}"

def main():
    p = argparse.ArgumentParser(description='Geographic midpoint of two coordinates.')
    p.add_argument("--lat1", type=float, default=30.0444, help='Latitude 1')
    p.add_argument("--lon1", type=float, default=31.2357, help='Longitude 1')
    p.add_argument("--lat2", type=float, default=31.2001, help='Latitude 2')
    p.add_argument("--lon2", type=float, default=29.9187, help='Longitude 2')
    p.add_argument("-o", "--output", help="Write result to this path instead of stdout")
    a = p.parse_args()
    emit(a, run(a))

if __name__ == "__main__":
    main()
