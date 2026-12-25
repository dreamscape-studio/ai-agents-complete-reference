#!/usr/bin/env python3
"""Normal density, cumulative probability and z-score for a value

Usage: python3 normal_pdf_cdf_zscore.py [--help] [options]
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
    z=(a.x-a.mean)/a.sd; pdf=math.exp(-z*z/2)/(a.sd*math.sqrt(2*math.pi))
    cdf=0.5*(1+math.erf(z/math.sqrt(2)))
    return f"z-score: {z:.4f}\npdf: {pdf:.6f}\nP(X<=x): {cdf:.6f}\npercentile: {cdf*100:.2f}" 


def main():
    p = argparse.ArgumentParser(description='Normal density, cumulative probability and z-score for a value')
    p.add_argument("--x", type=float, default=115.0, help='Value')
    p.add_argument("--mean", type=float, default=100.0, help='Mean')
    p.add_argument("--sd", type=float, default=15.0, help='Standard deviation')
    a = p.parse_args()
    print(run(a))


if __name__ == "__main__":
    main()
