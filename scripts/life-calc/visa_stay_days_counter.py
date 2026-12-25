#!/usr/bin/env python3
"""Days used in a rolling 180-day visa window (90-day limit)

Usage: python3 visa_stay_days_counter.py [--help] [options]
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
    used=sum(int(x) for x in a.stays.split(","))
    return f"days used in {a.window}-day window: {used}\nremaining: {a.limit-used}\nwithin limit: {used<=a.limit}" 


def main():
    p = argparse.ArgumentParser(description='Days used in a rolling 180-day visa window (90-day limit)')
    p.add_argument("--stays", type=str, default='20,35,15', help='Past stay lengths in days within window')
    p.add_argument("--limit", type=int, default=90, help='Day limit')
    p.add_argument("--window", type=int, default=180, help='Window days')
    a = p.parse_args()
    print(run(a))


if __name__ == "__main__":
    main()
