#!/usr/bin/env python3
"""Longest palindromic substring by centre expansion

Usage: python3 longest_palindromic_substring.py [--help] [options]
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
    t=a.text; best=""
    for centre in range(len(t)):
        for lo,hi in [(centre,centre),(centre,centre+1)]:
            while lo>=0 and hi<len(t) and t[lo]==t[hi]: lo-=1; hi+=1
            cand=t[lo+1:hi]
            if len(cand)>len(best): best=cand
    return f"longest palindrome: {best!r}\nlength: {len(best)}" 


def main():
    p = argparse.ArgumentParser(description='Longest palindromic substring by centre expansion')
    p.add_argument("--text", type=str, default='forgeeksskeegfor', help='Text')
    a = p.parse_args()
    print(run(a))


if __name__ == "__main__":
    main()
