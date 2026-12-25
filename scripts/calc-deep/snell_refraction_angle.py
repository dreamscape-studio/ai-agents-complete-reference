#!/usr/bin/env python3
"""Snell refraction angle and critical angle between two media

Usage: python3 snell_refraction_angle.py [--help] [options]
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
    s2=a.n1*math.sin(math.radians(a.angle_deg))/a.n2
    if s2>1: return "total internal reflection (no refracted ray)"
    crit=math.degrees(math.asin(a.n2/a.n1)) if a.n1>a.n2 else None
    return f"refracted angle deg: {math.degrees(math.asin(s2)):.4f}\ncritical angle deg: {crit}" 


def main():
    p = argparse.ArgumentParser(description='Snell refraction angle and critical angle between two media')
    p.add_argument("--n1", type=float, default=1.0, help='Refractive index medium 1')
    p.add_argument("--n2", type=float, default=1.5, help='Refractive index medium 2')
    p.add_argument("--angle-deg", type=float, default=40.0, help='Incidence angle degrees')
    a = p.parse_args()
    print(run(a))


if __name__ == "__main__":
    main()
