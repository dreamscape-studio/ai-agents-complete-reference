#!/usr/bin/env python3
"""Partial sums of the harmonic series versus ln(n)+gamma

Usage: python3 harmonic_series_partial.py [--help] [options]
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
    h=sum(1/k for k in range(1,a.n+1)); approx=math.log(a.n)+0.5772156649+1/(2*a.n)
    return f"H({a.n}): {h:.10f}\nln(n)+gamma+1/(2n): {approx:.10f}\ndifference: {h-approx:.3e}" 


def main():
    p = argparse.ArgumentParser(description='Partial sums of the harmonic series versus ln(n)+gamma')
    p.add_argument("--n", type=int, default=1000, help='Number of terms')
    a = p.parse_args()
    print(run(a))


if __name__ == "__main__":
    main()
