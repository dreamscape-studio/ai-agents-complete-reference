#!/usr/bin/env python3
"""Approximate daylight hours from latitude and day of year

Usage: python3 daylight_hours_latitude_approx.py [--help] [options]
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
    decl=-23.44*math.cos(math.radians(360/365*(a.day_of_year+10)))
    lat=math.radians(a.latitude); d=math.radians(decl)
    cos_h=max(-1,min(1,-math.tan(lat)*math.tan(d)))
    hours=2*math.degrees(math.acos(cos_h))/15
    return f"solar declination deg: {decl:.2f}\ndaylight hours approx: {hours:.2f}" 


def main():
    p = argparse.ArgumentParser(description='Approximate daylight hours from latitude and day of year')
    p.add_argument("--latitude", type=float, default=30.0, help='Latitude degrees')
    p.add_argument("--day-of-year", type=int, default=172, help='Day of year 1-365')
    a = p.parse_args()
    print(run(a))


if __name__ == "__main__":
    main()
