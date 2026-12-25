#!/usr/bin/env python3
"""Parking cost with hourly rate and a daily cap over several days

Usage: python3 parking_cost_daily_cap.py [--help] [options]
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
    per_day=min(a.hours*a.hourly_rate,a.daily_cap)
    return f"uncapped per day: {a.hours*a.hourly_rate:.2f}\ncharged per day: {per_day:.2f}\ntotal {a.days} days: {per_day*a.days:.2f}" 


def main():
    p = argparse.ArgumentParser(description='Parking cost with hourly rate and a daily cap over several days')
    p.add_argument("--hours", type=float, default=9.5, help='Hours parked per day')
    p.add_argument("--hourly-rate", type=float, default=2.5, help='Hourly rate')
    p.add_argument("--daily-cap", type=float, default=16.0, help='Daily cap')
    p.add_argument("--days", type=int, default=5, help='Days')
    a = p.parse_args()
    print(run(a))


if __name__ == "__main__":
    main()
