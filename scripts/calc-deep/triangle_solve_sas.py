#!/usr/bin/env python3
"""Solve a triangle from two sides and the included angle (law of cosines)

Usage: python3 triangle_solve_sas.py [--help] [options]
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
    A=math.radians(a.angle_a_deg)
    side_a=math.sqrt(a.side_b**2+a.side_c**2-2*a.side_b*a.side_c*math.cos(A))
    area=0.5*a.side_b*a.side_c*math.sin(A)
    B=math.degrees(math.acos((side_a**2+a.side_c**2-a.side_b**2)/(2*side_a*a.side_c)))
    return f"side a: {side_a:.6f}\narea: {area:.6f}\nangle B deg: {B:.4f}\nangle C deg: {180-a.angle_a_deg-B:.4f}" 


def main():
    p = argparse.ArgumentParser(description='Solve a triangle from two sides and the included angle (law of cosines)')
    p.add_argument("--side-b", type=float, default=7.0, help='Side b')
    p.add_argument("--side-c", type=float, default=5.0, help='Side c')
    p.add_argument("--angle-a-deg", type=float, default=60.0, help='Included angle A, degrees')
    a = p.parse_args()
    print(run(a))


if __name__ == "__main__":
    main()
