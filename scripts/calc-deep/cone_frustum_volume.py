#!/usr/bin/env python3
"""Volume and lateral surface area of a conical frustum

Usage: python3 cone_frustum_volume.py [--help] [options]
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
    R,r,h=a.radius_big,a.radius_small,a.height
    vol=math.pi*h*(R*R+R*r+r*r)/3; slant=math.hypot(h,R-r)
    lat=math.pi*(R+r)*slant
    return f"volume: {vol:.6f}\nslant height: {slant:.6f}\nlateral area: {lat:.6f}" 


def main():
    p = argparse.ArgumentParser(description='Volume and lateral surface area of a conical frustum')
    p.add_argument("--radius-big", type=float, default=6.0, help='Lower radius')
    p.add_argument("--radius-small", type=float, default=3.0, help='Upper radius')
    p.add_argument("--height", type=float, default=4.0, help='Height')
    a = p.parse_args()
    print(run(a))


if __name__ == "__main__":
    main()
