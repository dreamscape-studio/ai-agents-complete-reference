#!/usr/bin/env python3
"""Raise a complex number to a power via polar form (De Moivre)

Usage: python3 complex_power_polar.py [--help] [options]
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
    r=math.hypot(a.real,a.imag); th=math.atan2(a.imag,a.real)
    rp=r**a.power; ang=a.power*th
    return f"modulus: {r:.6f} argument deg: {math.degrees(th):.4f}\nresult: {rp*math.cos(ang):.6f} + {rp*math.sin(ang):.6f}i" 


def main():
    p = argparse.ArgumentParser(description='Raise a complex number to a power via polar form (De Moivre)')
    p.add_argument("--real", type=float, default=1.0, help='Real part')
    p.add_argument("--imag", type=float, default=1.0, help='Imaginary part')
    p.add_argument("--power", type=int, default=8, help='Integer power')
    a = p.parse_args()
    print(run(a))


if __name__ == "__main__":
    main()
