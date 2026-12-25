#!/usr/bin/env python3
"""Integrate tabulated values with Simpson's rule (even interval count)

Usage: python3 integral_simpson_table.py [--help] [options]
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
    y=[float(v) for v in a.values.split(",") if v.strip()]
    if len(y)<3 or len(y)%2==0: return "need an odd number of points (>=3)"
    total=y[0]+y[-1]+4*sum(y[1:-1:2])+2*sum(y[2:-1:2])
    return f"points: {len(y)}\nSimpson integral: {a.dx*total/3:.6f}" 


def main():
    p = argparse.ArgumentParser(description="Integrate tabulated values with Simpson's rule (even interval count)")
    p.add_argument("--values", type=str, default='0,1,4,9,16,25,36', help='Comma-separated y values')
    p.add_argument("--dx", type=float, default=1.0, help='Spacing')
    a = p.parse_args()
    print(run(a))


if __name__ == "__main__":
    main()
