#!/usr/bin/env python3
"""Pro-rata salary for starting or leaving mid-month

Usage: python3 prorata_salary_midmonth.py [--help] [options]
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
    pay=a.monthly_salary*a.days_worked/a.days_in_month
    return f"daily rate: {a.monthly_salary/a.days_in_month:.2f}\npro-rata pay: {pay:.2f}" 


def main():
    p = argparse.ArgumentParser(description='Pro-rata salary for starting or leaving mid-month')
    p.add_argument("--monthly-salary", type=float, default=3000.0, help='Full monthly salary')
    p.add_argument("--days-worked", type=int, default=17, help='Calendar days worked')
    p.add_argument("--days-in-month", type=int, default=30, help='Days in month')
    a = p.parse_args()
    print(run(a))


if __name__ == "__main__":
    main()
