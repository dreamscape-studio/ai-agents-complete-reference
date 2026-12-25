#!/usr/bin/env python3
"""Area, apothem and interior angle of a regular polygon

Usage: python3 regular_polygon_apothem.py [--help] [options]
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
    n=a.sides; ap=a.side/(2*math.tan(math.pi/n)); area=n*a.side*ap/2
    return f"apothem: {ap:.6f}\narea: {area:.6f}\ninterior angle deg: {(n-2)*180/n:.4f}\ncircumradius: {a.side/(2*math.sin(math.pi/n)):.6f}" 


def main():
    p = argparse.ArgumentParser(description='Area, apothem and interior angle of a regular polygon')
    p.add_argument("--sides", type=int, default=6, help='Number of sides')
    p.add_argument("--side", type=float, default=4.0, help='Side length')
    a = p.parse_args()
    print(run(a))


if __name__ == "__main__":
    main()
