#!/usr/bin/env python3
"""Lifetime value to acquisition cost ratio and implied lifetime

Usage: python3 ltv_cac_ratio_health.py [--help] [options]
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
    lifetime=100/a.churn_percent; ltv=a.monthly_revenue*a.margin_percent/100*lifetime
    return f"expected lifetime months: {lifetime:.2f}\nLTV: {ltv:.2f}\nLTV/CAC: {ltv/a.cac:.2f}" 


def main():
    p = argparse.ArgumentParser(description='Lifetime value to acquisition cost ratio and implied lifetime')
    p.add_argument("--monthly-revenue", type=float, default=80.0, help='Monthly revenue')
    p.add_argument("--margin-percent", type=float, default=75.0, help='Gross margin percent')
    p.add_argument("--churn-percent", type=float, default=4.0, help='Monthly churn percent')
    p.add_argument("--cac", type=float, default=500.0, help='Acquisition cost')
    a = p.parse_args()
    print(run(a))


if __name__ == "__main__":
    main()
