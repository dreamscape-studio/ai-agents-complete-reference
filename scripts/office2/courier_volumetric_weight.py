#!/usr/bin/env python3
"""Courier chargeable weight: greater of actual and volumetric weight

Usage: python3 courier_volumetric_weight.py [--help] [options]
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
    vol=a.length_cm*a.width_cm*a.height_cm/a.divisor
    return f"volumetric kg: {vol:.2f}\nactual kg: {a.actual_kg}\nchargeable kg: {max(vol,a.actual_kg):.2f}" 


def main():
    p = argparse.ArgumentParser(description='Courier chargeable weight: greater of actual and volumetric weight')
    p.add_argument("--length-cm", type=float, default=60.0, help='Length cm')
    p.add_argument("--width-cm", type=float, default=40.0, help='Width cm')
    p.add_argument("--height-cm", type=float, default=30.0, help='Height cm')
    p.add_argument("--actual-kg", type=float, default=8.0, help='Actual weight kg')
    p.add_argument("--divisor", type=float, default=5000.0, help='Volumetric divisor')
    a = p.parse_args()
    print(run(a))


if __name__ == "__main__":
    main()
