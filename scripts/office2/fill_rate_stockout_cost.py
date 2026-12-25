#!/usr/bin/env python3
"""Order fill rate and estimated stockout cost

Usage: python3 fill_rate_stockout_cost.py [--help] [options]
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
    unfilled=a.ordered-a.filled
    return f"fill rate: {a.filled/a.ordered*100:.2f}%\nunfilled: {unfilled}\nlost margin: {unfilled*a.margin_per_unit:.2f}" 


def main():
    p = argparse.ArgumentParser(description='Order fill rate and estimated stockout cost')
    p.add_argument("--ordered", type=int, default=1000, help='Units ordered')
    p.add_argument("--filled", type=int, default=940, help='Units filled from stock')
    p.add_argument("--margin-per-unit", type=float, default=6.0, help='Margin lost per unfilled unit')
    a = p.parse_args()
    print(run(a))


if __name__ == "__main__":
    main()
