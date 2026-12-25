#!/usr/bin/env python3
"""Office floor electricity cost from equipment load and tariff

Usage: python3 office_energy_cost_floor.py [--help] [options]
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
    kwh=a.load_kw*a.hours_per_day*a.days_per_month
    return f"monthly kWh: {kwh:.1f}\nmonthly cost: {kwh*a.tariff:.2f}\nannual cost: {kwh*a.tariff*12:.2f}" 


def main():
    p = argparse.ArgumentParser(description='Office floor electricity cost from equipment load and tariff')
    p.add_argument("--load-kw", type=float, default=18.0, help='Average load kW')
    p.add_argument("--hours-per-day", type=float, default=10.0, help='Hours per day')
    p.add_argument("--days-per-month", type=int, default=22, help='Working days per month')
    p.add_argument("--tariff", type=float, default=0.22, help='Price per kWh')
    a = p.parse_args()
    print(run(a))


if __name__ == "__main__":
    main()
