#!/usr/bin/env python3
"""Volume and surface area of a torus

Usage: python3 torus_volume_surface.py [--help] [options]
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
    R,r=a.major_radius,a.minor_radius
    return f"volume: {2*math.pi**2*R*r*r:.6f}\nsurface area: {4*math.pi**2*R*r:.6f}\ninner hole radius: {R-r:.6f}" 


def main():
    p = argparse.ArgumentParser(description='Volume and surface area of a torus')
    p.add_argument("--major-radius", type=float, default=10.0, help='Distance from centre to tube centre')
    p.add_argument("--minor-radius", type=float, default=3.0, help='Tube radius')
    a = p.parse_args()
    print(run(a))


if __name__ == "__main__":
    main()
