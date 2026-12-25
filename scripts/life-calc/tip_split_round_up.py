#!/usr/bin/env python3
"""Split a restaurant bill plus tip, rounded up per person

Usage: python3 tip_split_round_up.py [--help] [options]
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
    total=a.bill*(1+a.tip_percent/100); each=total/a.people; rounded=math.ceil(each)
    return f"total with tip: {total:.2f}\nexact each: {each:.2f}\nrounded up each: {rounded:.2f} (collects {rounded*a.people:.2f})" 


def main():
    p = argparse.ArgumentParser(description='Split a restaurant bill plus tip, rounded up per person')
    p.add_argument("--bill", type=float, default=143.6, help='Bill total')
    p.add_argument("--tip-percent", type=float, default=12.5, help='Tip percent')
    p.add_argument("--people", type=int, default=5, help='People')
    a = p.parse_args()
    print(run(a))


if __name__ == "__main__":
    main()
