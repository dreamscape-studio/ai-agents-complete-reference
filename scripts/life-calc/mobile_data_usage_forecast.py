#!/usr/bin/env python3
"""Forecast mobile data use and the day the allowance runs out

Usage: python3 mobile_data_usage_forecast.py [--help] [options]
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
    daily=a.used_gb/a.day_of_month; projected=daily*a.days_in_month
    runs_out=a.allowance_gb/daily if daily else float("inf")
    return f"daily average GB: {daily:.3f}\nprojected month GB: {projected:.2f}\nallowance lasts until day: {runs_out:.1f}" 


def main():
    p = argparse.ArgumentParser(description='Forecast mobile data use and the day the allowance runs out')
    p.add_argument("--allowance-gb", type=float, default=20.0, help='Monthly allowance GB')
    p.add_argument("--used-gb", type=float, default=13.5, help='Used so far GB')
    p.add_argument("--day-of-month", type=int, default=18, help='Current day of month')
    p.add_argument("--days-in-month", type=int, default=30, help='Days in month')
    a = p.parse_args()
    print(run(a))


if __name__ == "__main__":
    main()
