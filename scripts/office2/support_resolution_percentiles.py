#!/usr/bin/env python3
"""Median and 90th-percentile support resolution times

Usage: python3 support_resolution_percentiles.py [--help] [options]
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
    vals=sorted(float(x) for x in a.hours.split(","))
    def pct(p):
        k=(len(vals)-1)*p; lo=math.floor(k); hi=math.ceil(k)
        return vals[lo] if lo==hi else vals[lo]+(vals[hi]-vals[lo])*(k-lo)
    return f"tickets: {len(vals)}\nmedian h: {pct(0.5):.2f}\np90 h: {pct(0.9):.2f}\nmean h: {statistics.mean(vals):.2f}" 


def main():
    p = argparse.ArgumentParser(description='Median and 90th-percentile support resolution times')
    p.add_argument("--hours", type=str, default='1,2,2,4,6,9,14,22,36,60', help='Resolution hours per ticket')
    a = p.parse_args()
    print(run(a))


if __name__ == "__main__":
    main()
