#!/usr/bin/env python3
"""Approximate moon phase from days since a known new moon

Usage: python3 moon_phase_approx.py [--help] [options]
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
    from datetime import datetime
    known=date(2000,1,6); target=datetime.strptime(a.date,"%Y-%m-%d").date()
    age=(target-known).days%29.530588853; frac=age/29.530588853
    names=["New","Waxing crescent","First quarter","Waxing gibbous","Full","Waning gibbous","Last quarter","Waning crescent"]
    name=names[int(frac*8+0.5)%8]; illum=(1-math.cos(2*math.pi*frac))/2
    return f"moon age days: {age:.2f}\nphase: {name}\nillumination approx: {illum*100:.1f}%" 


def main():
    p = argparse.ArgumentParser(description='Approximate moon phase from days since a known new moon')
    p.add_argument("--date", type=str, default='2026-12-25', help='Date YYYY-MM-DD')
    a = p.parse_args()
    print(run(a))


if __name__ == "__main__":
    main()
