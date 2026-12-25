#!/usr/bin/env python3
"""Exact age in years, days lived and days to next birthday

Usage: python3 birthday_age_exact_countdown.py [--help] [options]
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
    from datetime import datetime
    birth=datetime.strptime(a.birthdate,"%Y-%m-%d").date()
    today=datetime.strptime(a.today,"%Y-%m-%d").date()
    age=today.year-birth.year-((today.month,today.day)<(birth.month,birth.day))
    next_b=date(today.year,birth.month,birth.day)
    if next_b<=today: next_b=date(today.year+1,birth.month,birth.day)
    return f"age: {age}\ndays lived: {(today-birth).days}\ndays to next birthday: {(next_b-today).days}" 


def main():
    p = argparse.ArgumentParser(description='Exact age in years, days lived and days to next birthday')
    p.add_argument("--birthdate", type=str, default='2001-12-13', help='Birthdate YYYY-MM-DD')
    p.add_argument("--today", type=str, default='2026-12-25', help='Reference date YYYY-MM-DD')
    a = p.parse_args()
    print(run(a))


if __name__ == "__main__":
    main()
