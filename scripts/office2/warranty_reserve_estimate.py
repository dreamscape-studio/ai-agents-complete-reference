#!/usr/bin/env python3
"""Warranty reserve from units sold, claim rate and average claim cost

Usage: python3 warranty_reserve_estimate.py [--help] [options]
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
    claims=a.units*a.claim_percent/100
    return f"expected claims: {claims:.0f}\nreserve needed: {claims*a.claim_cost:.2f}\nper unit sold: {claims*a.claim_cost/a.units:.4f}" 


def main():
    p = argparse.ArgumentParser(description='Warranty reserve from units sold, claim rate and average claim cost')
    p.add_argument("--units", type=int, default=50000, help='Units sold')
    p.add_argument("--claim-percent", type=float, default=2.4, help='Expected claim rate percent')
    p.add_argument("--claim-cost", type=float, default=85.0, help='Average claim cost')
    a = p.parse_args()
    print(run(a))


if __name__ == "__main__":
    main()
