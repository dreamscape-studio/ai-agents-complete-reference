#!/usr/bin/env python3
"""Decode a tyre DOT week/year code and tyre age

Usage: python3 car_tyre_age_decode.py [--help] [options]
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
    week=int(a.dot_code[:2]); year=2000+int(a.dot_code[2:])
    return f"manufactured: week {week} of {year}\nage years approx: {a.current_year-year}\nreplace guidance (6+ years): {a.current_year-year>=6}" 


def main():
    p = argparse.ArgumentParser(description='Decode a tyre DOT week/year code and tyre age')
    p.add_argument("--dot-code", type=str, default='3522', help='Last four DOT digits WWYY')
    p.add_argument("--current-year", type=int, default=2026, help='Current year')
    a = p.parse_args()
    print(run(a))


if __name__ == "__main__":
    main()
