#!/usr/bin/env python3
"""Inradius, circumradius and semiperimeter of a triangle from its sides

Usage: python3 triangle_inradius_circumradius.py [--help] [options]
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
    x,y,z=a.a_side,a.b_side,a.c_side; sp=(x+y+z)/2
    area=math.sqrt(sp*(sp-x)*(sp-y)*(sp-z))
    return f"semiperimeter: {sp:.6f}\narea: {area:.6f}\ninradius: {area/sp:.6f}\ncircumradius: {x*y*z/(4*area):.6f}" 


def main():
    p = argparse.ArgumentParser(description='Inradius, circumradius and semiperimeter of a triangle from its sides')
    p.add_argument("--a-side", type=float, default=3.0, help='Side a')
    p.add_argument("--b-side", type=float, default=4.0, help='Side b')
    p.add_argument("--c-side", type=float, default=5.0, help='Side c')
    a = p.parse_args()
    print(run(a))


if __name__ == "__main__":
    main()
