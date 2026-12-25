#!/usr/bin/env python3
"""Inventory shrinkage between book stock and counted stock

Usage: python3 inventory_shrinkage_rate.py [--help] [options]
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
    lost=a.book_units-a.counted_units
    return f"missing units: {lost:.0f}\nshrinkage rate: {lost/a.book_units*100:.2f}%\nvalue lost: {lost*a.unit_cost:.2f}" 


def main():
    p = argparse.ArgumentParser(description='Inventory shrinkage between book stock and counted stock')
    p.add_argument("--book-units", type=float, default=5200.0, help='Book units')
    p.add_argument("--counted-units", type=float, default=4980.0, help='Counted units')
    p.add_argument("--unit-cost", type=float, default=12.0, help='Cost per unit')
    a = p.parse_args()
    print(run(a))


if __name__ == "__main__":
    main()
