#!/usr/bin/env python3
"""Taylor series approximation of sin(x) with error per term count

Usage: python3 taylor_sin_approx_error.py [--help] [options]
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
    rows=[]; total=0.0
    for k in range(a.terms):
        total+=((-1)**k)*a.x**(2*k+1)/math.factorial(2*k+1)
        rows.append(f"terms {k+1}: approx={total:.10f} error={abs(total-math.sin(a.x)):.3e}")
    return "\n".join(rows)+f"\nexact sin: {math.sin(a.x):.10f}" 


def main():
    p = argparse.ArgumentParser(description='Taylor series approximation of sin(x) with error per term count')
    p.add_argument("--x", type=float, default=1.0, help='Angle in radians')
    p.add_argument("--terms", type=int, default=6, help='Number of terms')
    a = p.parse_args()
    print(run(a))


if __name__ == "__main__":
    main()
