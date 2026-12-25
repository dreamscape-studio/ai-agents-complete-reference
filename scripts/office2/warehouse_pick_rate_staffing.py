#!/usr/bin/env python3
"""Pickers needed to clear an order wave in a time window

Usage: python3 warehouse_pick_rate_staffing.py [--help] [options]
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
    hours=a.order_lines/a.lines_per_hour; pickers=math.ceil(hours/a.window_hours)
    return f"picker-hours needed: {hours:.2f}\npickers for {a.window_hours}h window: {pickers}" 


def main():
    p = argparse.ArgumentParser(description='Pickers needed to clear an order wave in a time window')
    p.add_argument("--order-lines", type=int, default=2400, help='Order lines to pick')
    p.add_argument("--lines-per-hour", type=float, default=85.0, help='Lines per picker-hour')
    p.add_argument("--window-hours", type=float, default=4.0, help='Hours available')
    a = p.parse_args()
    print(run(a))


if __name__ == "__main__":
    main()
