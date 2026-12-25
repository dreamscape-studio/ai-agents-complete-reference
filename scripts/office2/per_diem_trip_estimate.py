#!/usr/bin/env python3
"""Per-diem trip estimate with partial first and last days

Usage: python3 per_diem_trip_estimate.py [--help] [options]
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
    total=a.daily_rate*(a.full_days+2*a.partial_rate)
    return f"travel days at {a.partial_rate:.0%}: 2\nfull days: {a.full_days}\ntotal per diem: {total:.2f}" 


def main():
    p = argparse.ArgumentParser(description='Per-diem trip estimate with partial first and last days')
    p.add_argument("--full-days", type=int, default=3, help='Full days away')
    p.add_argument("--daily-rate", type=float, default=60.0, help='Per-diem rate')
    p.add_argument("--partial-rate", type=float, default=0.75, help='Fraction for travel days')
    a = p.parse_args()
    print(run(a))


if __name__ == "__main__":
    main()
