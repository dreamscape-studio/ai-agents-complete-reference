#!/usr/bin/env python3
"""Polygon area and perimeter from ordered vertices (shoelace formula)

Usage: python3 polygon_area_shoelace.py [--help] [options]
Runs with sensible demo defaults when called with no arguments.
Source: original
Licence: MIT
Safety: offline, standard library only, print-only; no network, no
deletion, no secrets, and no writing outside stdout.
"""
import argparse
import math
import re
import statistics
from collections import Counter
from datetime import date, timedelta


def run(a):
    pts=[tuple(map(float,p.split(":"))) for p in a.points.split(",")]
    area=abs(sum(pts[k][0]*pts[(k+1)%len(pts)][1]-pts[(k+1)%len(pts)][0]*pts[k][1] for k in range(len(pts))))/2
    per=sum(math.dist(pts[k],pts[(k+1)%len(pts)]) for k in range(len(pts)))
    return f"vertices: {len(pts)}\narea: {area:.6f}\nperimeter: {per:.6f}" 


def main():
    p = argparse.ArgumentParser(description='Polygon area and perimeter from ordered vertices (shoelace formula)')
    p.add_argument("--points", type=str, default='0:0,4:0,4:3,1:5,0:3', help='x:y vertices in order')
    a = p.parse_args()
    print(run(a))


if __name__ == "__main__":
    main()
