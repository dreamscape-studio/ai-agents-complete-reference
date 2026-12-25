#!/usr/bin/env python3
"""Apply quantity-tier discounts to a quote line

Usage: python3 tiered_discount_quote.py [--help] [options]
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
    tiers=[(500,0.20),(100,0.10),(50,0.05),(0,0.0)]
    rate=next(r for threshold,r in tiers if a.quantity>=threshold)
    total=a.quantity*a.unit_price*(1-rate)
    return f"discount rate: {rate*100:.0f}%\nlist total: {a.quantity*a.unit_price:.2f}\nquoted total: {total:.2f}\neffective unit: {total/a.quantity:.2f}" 


def main():
    p = argparse.ArgumentParser(description='Apply quantity-tier discounts to a quote line')
    p.add_argument("--quantity", type=int, default=250, help='Units')
    p.add_argument("--unit-price", type=float, default=40.0, help='List unit price')
    a = p.parse_args()
    print(run(a))


if __name__ == "__main__":
    main()
