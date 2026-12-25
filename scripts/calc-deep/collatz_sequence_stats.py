#!/usr/bin/env python3
"""Collatz sequence length, peak and trajectory for a starting value

Usage: python3 collatz_sequence_stats.py [--help] [options]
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
    n=a.start; seq=[n]
    while n!=1 and len(seq)<10000:
        n=n//2 if n%2==0 else 3*n+1; seq.append(n)
    return f"steps to 1: {len(seq)-1}\npeak: {max(seq)}\nfirst 20: {seq[:20]}" 


def main():
    p = argparse.ArgumentParser(description='Collatz sequence length, peak and trajectory for a starting value')
    p.add_argument("--start", type=int, default=27, help='Starting positive integer')
    a = p.parse_args()
    print(run(a))


if __name__ == "__main__":
    main()
