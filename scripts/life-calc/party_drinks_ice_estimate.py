#!/usr/bin/env python3
"""Party drinks and ice estimate by guests and duration

Usage: python3 party_drinks_ice_estimate.py [--help] [options]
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
    drinks=a.guests*a.hours*a.drinks_per_hour
    return f"drinks needed: {math.ceil(drinks)}\nice kg: {a.guests*a.ice_kg_per_guest:.1f}\ncups (with 20% spare): {math.ceil(a.guests*1.2)}" 


def main():
    p = argparse.ArgumentParser(description='Party drinks and ice estimate by guests and duration')
    p.add_argument("--guests", type=int, default=30, help='Guests')
    p.add_argument("--hours", type=float, default=4.0, help='Party hours')
    p.add_argument("--drinks-per-hour", type=float, default=1.2, help='Drinks per guest per hour')
    p.add_argument("--ice-kg-per-guest", type=float, default=0.5, help='Ice kg per guest')
    a = p.parse_args()
    print(run(a))


if __name__ == "__main__":
    main()
