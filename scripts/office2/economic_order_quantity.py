#!/usr/bin/env python3
"""Economic order quantity balancing ordering and holding costs

Usage: python3 economic_order_quantity.py [--help] [options]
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
    eoq=math.sqrt(2*a.annual_demand*a.order_cost/a.holding_cost)
    orders=a.annual_demand/eoq
    return f"EOQ: {eoq:.2f} units\norders per year: {orders:.2f}\nannual ordering+holding cost: {orders*a.order_cost+eoq/2*a.holding_cost:.2f}" 


def main():
    p = argparse.ArgumentParser(description='Economic order quantity balancing ordering and holding costs')
    p.add_argument("--annual-demand", type=float, default=10000.0, help='Units per year')
    p.add_argument("--order-cost", type=float, default=50.0, help='Cost per order')
    p.add_argument("--holding-cost", type=float, default=2.0, help='Holding cost per unit per year')
    a = p.parse_args()
    print(run(a))


if __name__ == "__main__":
    main()
