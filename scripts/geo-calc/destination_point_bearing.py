#!/usr/bin/env python3
# destination_point_bearing.py
# Source: original (written for this reference collection; not collected from an external project)
# Author: ai-agents-complete-reference contributors
# Licence: MIT
# Source URL: none (original work)
# Usage: python3 destination_point_bearing.py --help
# Safety: local only; no network, no deletion, no external commands, no secrets;
#         writes only to an explicit --output path, otherwise prints to stdout.
"""Destination coordinate from start, bearing and distance.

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
    d=a.distance_km/6371.0088; br=math.radians(a.bearing_deg); p1=math.radians(a.lat); l1=math.radians(a.lon)
    p2=math.asin(math.sin(p1)*math.cos(d)+math.cos(p1)*math.sin(d)*math.cos(br))
    l2=l1+math.atan2(math.sin(br)*math.sin(d)*math.cos(p1),math.cos(d)-math.sin(p1)*math.sin(p2))
    return f"destination lat={math.degrees(p2):.6f}, lon={((math.degrees(l2)+540)%360)-180:.6f}"

def main():
    p = argparse.ArgumentParser(description='Destination coordinate from start, bearing and distance.')
    p.add_argument("--lat", type=float, default=30.0444, help='Start latitude')
    p.add_argument("--lon", type=float, default=31.2357, help='Start longitude')
    p.add_argument("--bearing-deg", type=float, default=45, help='Bearing degrees')
    p.add_argument("--distance-km", type=float, default=100, help='Distance km')
    p.add_argument("-o", "--output", help="Write result to this path instead of stdout")
    a = p.parse_args()
    emit(a, run(a))

if __name__ == "__main__":
    main()
