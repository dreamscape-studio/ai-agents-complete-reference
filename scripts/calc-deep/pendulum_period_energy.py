#!/usr/bin/env python3
"""Simple pendulum period, frequency and maximum speed from amplitude

Usage: python3 pendulum_period_energy.py [--help] [options]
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
    period=2*math.pi*math.sqrt(a.length_m/a.gravity)
    h=a.length_m*(1-math.cos(math.radians(a.angle_deg)))
    return f"period s: {period:.6f}\nfrequency Hz: {1/period:.6f}\ndrop height m: {h:.6f}\nmax speed m/s: {math.sqrt(2*a.gravity*h):.6f}" 


def main():
    p = argparse.ArgumentParser(description='Simple pendulum period, frequency and maximum speed from amplitude')
    p.add_argument("--length-m", type=float, default=1.0, help='Pendulum length m')
    p.add_argument("--angle-deg", type=float, default=20.0, help='Release angle degrees')
    p.add_argument("--gravity", type=float, default=9.81, help='Gravity')
    a = p.parse_args()
    print(run(a))


if __name__ == "__main__":
    main()
