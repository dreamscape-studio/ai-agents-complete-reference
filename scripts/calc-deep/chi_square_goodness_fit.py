#!/usr/bin/env python3
"""Chi-square statistic for observed versus expected category counts

Usage: python3 chi_square_goodness_fit.py [--help] [options]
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
    o=[float(x) for x in a.observed.split(",")]; e=[float(x) for x in a.expected.split(",")]
    chi=sum((x-y)**2/y for x,y in zip(o,e))
    return f"categories: {len(o)}\nchi-square: {chi:.6f}\ndegrees of freedom: {len(o)-1}" 


def main():
    p = argparse.ArgumentParser(description='Chi-square statistic for observed versus expected category counts')
    p.add_argument("--observed", type=str, default='18,25,30,27', help='Observed counts')
    p.add_argument("--expected", type=str, default='25,25,25,25', help='Expected counts')
    a = p.parse_args()
    print(run(a))


if __name__ == "__main__":
    main()
