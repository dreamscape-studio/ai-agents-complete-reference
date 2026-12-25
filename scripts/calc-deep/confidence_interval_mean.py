#!/usr/bin/env python3
"""Build a normal-approximation confidence interval for a mean

Usage: python3 confidence_interval_mean.py [--help] [options]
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
    v=[float(x) for x in a.values.split(",") if x.strip()]
    m=statistics.mean(v); sd=statistics.stdev(v); margin=a.z*sd/math.sqrt(len(v))
    return f"n: {len(v)}\nmean: {m:.4f}\nsample sd: {sd:.4f}\ninterval: [{m-margin:.4f}, {m+margin:.4f}]" 


def main():
    p = argparse.ArgumentParser(description='Build a normal-approximation confidence interval for a mean')
    p.add_argument("--values", type=str, default='12,15,14,13,16,14,15', help='Comma-separated sample')
    p.add_argument("--z", type=float, default=1.96, help='z multiplier (1.96 for 95%)')
    a = p.parse_args()
    print(run(a))


if __name__ == "__main__":
    main()
