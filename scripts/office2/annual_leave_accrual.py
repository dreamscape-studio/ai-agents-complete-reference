#!/usr/bin/env python3
"""Annual leave accrued so far and remaining balance

Usage: python3 annual_leave_accrual.py [--help] [options]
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
    accrued=a.annual_days*a.months_worked/12
    return f"accrued: {accrued:.2f} days\ntaken: {a.days_taken}\nbalance: {accrued-a.days_taken:.2f} days" 


def main():
    p = argparse.ArgumentParser(description='Annual leave accrued so far and remaining balance')
    p.add_argument("--annual-days", type=float, default=25.0, help='Annual entitlement days')
    p.add_argument("--months-worked", type=int, default=7, help='Months worked this leave year')
    p.add_argument("--days-taken", type=float, default=9.0, help='Days already taken')
    a = p.parse_args()
    print(run(a))


if __name__ == "__main__":
    main()
