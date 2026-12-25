#!/usr/bin/env python3
"""Ellipse area and Ramanujan perimeter approximation, with eccentricity

Usage: python3 ellipse_area_perimeter.py [--help] [options]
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
    x,y=a.semi_major,a.semi_minor; area=math.pi*x*y
    h=((x-y)/(x+y))**2; per=math.pi*(x+y)*(1+3*h/(10+math.sqrt(4-3*h)))
    ecc=math.sqrt(1-(min(x,y)/max(x,y))**2)
    return f"area: {area:.6f}\nperimeter approx: {per:.6f}\neccentricity: {ecc:.6f}" 


def main():
    p = argparse.ArgumentParser(description='Ellipse area and Ramanujan perimeter approximation, with eccentricity')
    p.add_argument("--semi-major", type=float, default=5.0, help='Semi-major axis')
    p.add_argument("--semi-minor", type=float, default=3.0, help='Semi-minor axis')
    a = p.parse_args()
    print(run(a))


if __name__ == "__main__":
    main()
