#!/usr/bin/env python3
"""Project monthly recurring revenue with growth and churn

Usage: python3 mrr_growth_projection.py [--help] [options]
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
    value=a.mrr; rows=[f"month 0: {value:.2f}"]
    for m in range(1,a.months+1):
        value=value*(1+a.growth_percent/100)*(1-a.churn_percent/100)
        if m in (3,6,12) or m==a.months: rows.append(f"month {m}: {value:.2f}")
    return "\n".join(rows)+f"\nARR at end: {value*12:.2f}" 


def main():
    p = argparse.ArgumentParser(description='Project monthly recurring revenue with growth and churn')
    p.add_argument("--mrr", type=float, default=50000.0, help='Current MRR')
    p.add_argument("--growth-percent", type=float, default=6.0, help='Monthly new-revenue growth percent')
    p.add_argument("--churn-percent", type=float, default=2.0, help='Monthly churn percent')
    p.add_argument("--months", type=int, default=12, help='Months to project')
    a = p.parse_args()
    print(run(a))


if __name__ == "__main__":
    main()
