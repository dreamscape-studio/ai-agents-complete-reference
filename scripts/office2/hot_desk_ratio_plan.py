#!/usr/bin/env python3
"""Desks needed for hybrid attendance at a target desk ratio

Usage: python3 hot_desk_ratio_plan.py [--help] [options]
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
    peak=a.staff*a.peak_attendance_percent/100
    desks=math.ceil(peak*(1+a.buffer_percent/100))
    return f"peak people in office: {peak:.1f}\ndesks with buffer: {desks}\ndesk:staff ratio: 1:{a.staff/desks:.2f}" 


def main():
    p = argparse.ArgumentParser(description='Desks needed for hybrid attendance at a target desk ratio')
    p.add_argument("--staff", type=int, default=120, help='Staff')
    p.add_argument("--peak-attendance-percent", type=float, default=65.0, help='Peak in-office percent')
    p.add_argument("--buffer-percent", type=float, default=10.0, help='Buffer percent')
    a = p.parse_args()
    print(run(a))


if __name__ == "__main__":
    main()
