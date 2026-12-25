#!/usr/bin/env python3
"""52-week savings challenge total with a weekly increment

Usage: python3 savings_challenge_52_week.py [--help] [options]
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
    total=sum(a.start_amount+a.increment*(w-1) for w in range(1,53))
    return f"week 52 amount: {a.start_amount+a.increment*51:.2f}\ntotal saved: {total:.2f}" 


def main():
    p = argparse.ArgumentParser(description='52-week savings challenge total with a weekly increment')
    p.add_argument("--start-amount", type=float, default=1.0, help='Week 1 amount')
    p.add_argument("--increment", type=float, default=1.0, help='Weekly increase')
    a = p.parse_args()
    print(run(a))


if __name__ == "__main__":
    main()
