#!/usr/bin/env python3
"""Compute and verify the ISBN-13 check digit

Usage: python3 isbn13_check_digit.py [--help] [options]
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
    d=[int(c) for c in a.isbn if c.isdigit()]
    check=(10-sum(v*(1 if k%2==0 else 3) for k,v in enumerate(d[:12]))%10)%10
    return f"expected check digit: {check}\ngiven: {d[12] if len(d)>12 else 'none'}\nvalid: {len(d)==13 and check==d[12]}" 


def main():
    p = argparse.ArgumentParser(description='Compute and verify the ISBN-13 check digit')
    p.add_argument("--isbn", type=str, default='9780306406157', help='ISBN-13 digits')
    a = p.parse_args()
    print(run(a))


if __name__ == "__main__":
    main()
