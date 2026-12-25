#!/usr/bin/env python3
"""Weekly screen time total and share of waking hours

Usage: python3 screen_time_weekly_total.py [--help] [options]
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
    weekly=a.hours_per_day*7; waking=(24-a.sleep_hours)*7
    return f"weekly screen hours: {weekly:.1f}\nshare of waking time: {weekly/waking*100:.1f}%\nyearly days equivalent: {weekly*52/24:.1f}" 


def main():
    p = argparse.ArgumentParser(description='Weekly screen time total and share of waking hours')
    p.add_argument("--hours-per-day", type=float, default=5.5, help='Average screen hours per day')
    p.add_argument("--sleep-hours", type=float, default=8.0, help='Sleep hours per day')
    a = p.parse_args()
    print(run(a))


if __name__ == "__main__":
    main()
