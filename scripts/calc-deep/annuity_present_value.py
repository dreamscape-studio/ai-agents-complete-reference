#!/usr/bin/env python3
"""Present value of a level annuity and of a perpetuity

Usage: python3 annuity_present_value.py [--help] [options]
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
    pv=a.payment*(1-(1+a.rate)**-a.periods)/a.rate
    return f"annuity present value: {pv:.2f}\nperpetuity value: {a.payment/a.rate:.2f}\ntotal paid: {a.payment*a.periods:.2f}" 


def main():
    p = argparse.ArgumentParser(description='Present value of a level annuity and of a perpetuity')
    p.add_argument("--payment", type=float, default=500.0, help='Payment per period')
    p.add_argument("--rate", type=float, default=0.04, help='Rate per period')
    p.add_argument("--periods", type=int, default=15, help='Number of payments')
    a = p.parse_args()
    print(run(a))


if __name__ == "__main__":
    main()
