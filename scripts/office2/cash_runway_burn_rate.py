#!/usr/bin/env python3
"""Cash runway from balance and monthly net burn

Usage: python3 cash_runway_burn_rate.py [--help] [options]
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
    months=a.cash/a.monthly_burn
    return f"runway months: {months:.2f}\nrunway weeks: {months*4.345:.1f}\ncash after 6 months: {a.cash-6*a.monthly_burn:.2f}" 


def main():
    p = argparse.ArgumentParser(description='Cash runway from balance and monthly net burn')
    p.add_argument("--cash", type=float, default=450000.0, help='Cash balance')
    p.add_argument("--monthly-burn", type=float, default=38000.0, help='Net monthly burn')
    a = p.parse_args()
    print(run(a))


if __name__ == "__main__":
    main()
