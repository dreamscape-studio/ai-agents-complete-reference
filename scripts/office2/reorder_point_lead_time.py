#!/usr/bin/env python3
"""Reorder point from daily demand, lead time and safety stock

Usage: python3 reorder_point_lead_time.py [--help] [options]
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
    rop=a.daily_demand*a.lead_days+a.safety_stock
    return f"lead-time demand: {a.daily_demand*a.lead_days:.2f}\nreorder point: {rop:.2f} units" 


def main():
    p = argparse.ArgumentParser(description='Reorder point from daily demand, lead time and safety stock')
    p.add_argument("--daily-demand", type=float, default=25.0, help='Average units per day')
    p.add_argument("--lead-days", type=float, default=6.0, help='Supplier lead time days')
    p.add_argument("--safety-stock", type=float, default=40.0, help='Safety stock units')
    a = p.parse_args()
    print(run(a))


if __name__ == "__main__":
    main()
