#!/usr/bin/env python3
"""Revenue effect of a price change given price elasticity of demand

Usage: python3 price_elasticity_revenue.py [--help] [options]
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
    qty_change=a.elasticity*a.price_change_percent
    new_price=a.price*(1+a.price_change_percent/100); new_qty=a.quantity*(1+qty_change/100)
    return (f"quantity change: {qty_change:.2f}%\nnew price: {new_price:.2f} new qty: {new_qty:.1f}\n"
            f"revenue before: {a.price*a.quantity:.2f} after: {new_price*new_qty:.2f}")


def main():
    p = argparse.ArgumentParser(description='Revenue effect of a price change given price elasticity of demand')
    p.add_argument("--price", type=float, default=50.0, help='Current price')
    p.add_argument("--quantity", type=float, default=1000.0, help='Current quantity')
    p.add_argument("--price-change-percent", type=float, default=10.0, help='Price change percent')
    p.add_argument("--elasticity", type=float, default=-1.4, help='Price elasticity')
    a = p.parse_args()
    print(run(a))


if __name__ == "__main__":
    main()
