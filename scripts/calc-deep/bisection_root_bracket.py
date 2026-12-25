#!/usr/bin/env python3
"""Bisection root-finding on a bracket for x^3-x-2

Usage: python3 bisection_root_bracket.py [--help] [options]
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
    fn=lambda x: x**3-x-2; lo,hi=a.low,a.high
    if fn(lo)*fn(hi)>0: return "bracket does not straddle a root"
    for _ in range(a.steps):
        mid=(lo+hi)/2
        if fn(lo)*fn(mid)<=0: hi=mid
        else: lo=mid
    return f"root approx: {(lo+hi)/2:.10f}\ninterval width: {hi-lo:.3e}\nf(root): {fn((lo+hi)/2):.3e}" 


def main():
    p = argparse.ArgumentParser(description='Bisection root-finding on a bracket for x^3-x-2')
    p.add_argument("--low", type=float, default=1.0, help='Bracket low')
    p.add_argument("--high", type=float, default=2.0, help='Bracket high')
    p.add_argument("--steps", type=int, default=25, help='Iterations')
    a = p.parse_args()
    print(run(a))


if __name__ == "__main__":
    main()
