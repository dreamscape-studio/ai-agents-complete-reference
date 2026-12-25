#!/usr/bin/env python3
"""Golden-section search for the minimum of (x-2)^2+1 on an interval

Usage: python3 golden_section_minimum.py [--help] [options]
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
    fn=lambda x: (x-2)**2+1; gr=(math.sqrt(5)-1)/2; lo,hi=a.low,a.high
    c=hi-gr*(hi-lo); d=lo+gr*(hi-lo)
    for _ in range(a.steps):
        if fn(c)<fn(d): hi,d=d,c; c=hi-gr*(hi-lo)
        else: lo,c=c,d; d=lo+gr*(hi-lo)
    x=(lo+hi)/2
    return f"minimum x approx: {x:.10f}\nf(x): {fn(x):.10f}\ninterval width: {hi-lo:.3e}" 


def main():
    p = argparse.ArgumentParser(description='Golden-section search for the minimum of (x-2)^2+1 on an interval')
    p.add_argument("--low", type=float, default=-5.0, help='Interval low')
    p.add_argument("--high", type=float, default=5.0, help='Interval high')
    p.add_argument("--steps", type=int, default=40, help='Iterations')
    a = p.parse_args()
    print(run(a))


if __name__ == "__main__":
    main()
