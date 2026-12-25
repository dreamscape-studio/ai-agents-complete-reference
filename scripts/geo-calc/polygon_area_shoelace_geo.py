#!/usr/bin/env python3
# polygon_area_shoelace_geo.py
# Source: original (written for this reference collection; not collected from an external project)
# Author: ai-agents-complete-reference contributors
# Licence: MIT
# Source URL: none (original work)
# Usage: python3 polygon_area_shoelace_geo.py --help
# Safety: local only; no network, no deletion, no external commands, no secrets;
#         writes only to an explicit --output path, otherwise prints to stdout.
"""Polygon area from x,y vertices (shoelace formula).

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
    pts=[]
    for part in a.vertices.split(";"):
        part=part.strip()
        if not part: continue
        x,y=part.split(","); pts.append((float(x),float(y)))
    area=0.0
    for i in range(len(pts)):
        x1,y1=pts[i]; x2,y2=pts[(i+1)%len(pts)]; area+=x1*y2-x2*y1
    area=abs(area)/2
    return f"polygon area={area:.3f} m2 ({area/10000:.4f} ha) from {len(pts)} vertices"

def main():
    p = argparse.ArgumentParser(description='Polygon area from x,y vertices (shoelace formula).')
    p.add_argument("--vertices", type=str, default='0,0;10,0;10,5;0,5', help='Vertices as x,y;x,y;... in metres')
    p.add_argument("-o", "--output", help="Write result to this path instead of stdout")
    a = p.parse_args()
    emit(a, run(a))

if __name__ == "__main__":
    main()
