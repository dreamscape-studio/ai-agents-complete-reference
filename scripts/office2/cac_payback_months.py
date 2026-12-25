#!/usr/bin/env python3
"""Months to recover customer acquisition cost from gross margin

Usage: python3 cac_payback_months.py [--help] [options]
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
    monthly_margin=a.monthly_revenue*a.margin_percent/100
    return f"monthly gross margin: {monthly_margin:.2f}\npayback months: {a.cac/monthly_margin:.2f}" 


def main():
    p = argparse.ArgumentParser(description='Months to recover customer acquisition cost from gross margin')
    p.add_argument("--cac", type=float, default=900.0, help='Acquisition cost per customer')
    p.add_argument("--monthly-revenue", type=float, default=120.0, help='Monthly revenue per customer')
    p.add_argument("--margin-percent", type=float, default=70.0, help='Gross margin percent')
    a = p.parse_args()
    print(run(a))


if __name__ == "__main__":
    main()
