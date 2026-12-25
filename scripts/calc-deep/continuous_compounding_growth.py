#!/usr/bin/env python3
"""Continuous compounding growth and doubling time

Usage: python3 continuous_compounding_growth.py [--help] [options]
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
    amt=a.principal*math.exp(a.rate*a.years)
    return f"amount: {amt:.2f}\ngrowth: {amt-a.principal:.2f}\ndoubling time years: {math.log(2)/a.rate:.4f}" 


def main():
    p = argparse.ArgumentParser(description='Continuous compounding growth and doubling time')
    p.add_argument("--principal", type=float, default=1000.0, help='Principal')
    p.add_argument("--rate", type=float, default=0.05, help='Annual rate as fraction')
    p.add_argument("--years", type=float, default=10.0, help='Years')
    a = p.parse_args()
    print(run(a))


if __name__ == "__main__":
    main()
