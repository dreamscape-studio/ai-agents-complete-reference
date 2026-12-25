#!/usr/bin/env python3
"""Coffee dose and water for a brew ratio and target volume

Usage: python3 coffee_brew_ratio.py [--help] [options]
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
    coffee=a.water_ml/a.ratio
    return f"coffee dose: {coffee:.1f} g\nwater: {a.water_ml:.0f} ml\nbloom water (2x dose): {coffee*2:.0f} ml" 


def main():
    p = argparse.ArgumentParser(description='Coffee dose and water for a brew ratio and target volume')
    p.add_argument("--water-ml", type=float, default=600.0, help='Water millilitres')
    p.add_argument("--ratio", type=float, default=15.0, help='Water-to-coffee ratio (15 means 1:15)')
    a = p.parse_args()
    print(run(a))


if __name__ == "__main__":
    main()
