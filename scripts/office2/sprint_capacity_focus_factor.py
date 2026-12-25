#!/usr/bin/env python3
"""Sprint capacity in story points from team size and focus factor

Usage: python3 sprint_capacity_focus_factor.py [--help] [options]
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
    capacity=a.developers*a.days*a.focus_percent/100*a.points_per_day
    return f"developer-days: {a.developers*a.days}\nfocused days: {a.developers*a.days*a.focus_percent/100:.1f}\ncapacity points: {capacity:.1f}" 


def main():
    p = argparse.ArgumentParser(description='Sprint capacity in story points from team size and focus factor')
    p.add_argument("--developers", type=int, default=6, help='Developers')
    p.add_argument("--days", type=int, default=10, help='Working days in sprint')
    p.add_argument("--focus-percent", type=float, default=70.0, help='Focus factor percent')
    p.add_argument("--points-per-day", type=float, default=1.2, help='Points per developer-day at full focus')
    a = p.parse_args()
    print(run(a))


if __name__ == "__main__":
    main()
