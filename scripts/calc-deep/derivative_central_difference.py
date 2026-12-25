#!/usr/bin/env python3
"""Estimate a derivative by central difference and compare step sizes

Usage: python3 derivative_central_difference.py [--help] [options]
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
    fn=lambda t: math.sin(t)*math.exp(t/3)
    rows=[]
    for h in (a.h,a.h/10,a.h/100):
        rows.append(f"h={h:g}: derivative={(fn(a.x+h)-fn(a.x-h))/(2*h):.10f}")
    return "f(x)=sin(x)*exp(x/3)\n" + "\n".join(rows)


def main():
    p = argparse.ArgumentParser(description='Estimate a derivative by central difference and compare step sizes')
    p.add_argument("--x", type=float, default=1.0, help='Point x')
    p.add_argument("--h", type=float, default=0.001, help='Step h')
    a = p.parse_args()
    print(run(a))


if __name__ == "__main__":
    main()
