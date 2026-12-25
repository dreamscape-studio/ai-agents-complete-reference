#!/usr/bin/env python3
"""Mileage expense claim at a per-kilometre rate with passenger uplift

Usage: python3 mileage_expense_claim.py [--help] [options]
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
    base=a.km*a.rate_per_km; uplift=a.km*0.05*a.passengers
    return f"base claim: {base:.2f}\npassenger uplift: {uplift:.2f}\ntotal: {base+uplift:.2f}" 


def main():
    p = argparse.ArgumentParser(description='Mileage expense claim at a per-kilometre rate with passenger uplift')
    p.add_argument("--km", type=float, default=342.0, help='Kilometres driven')
    p.add_argument("--rate-per-km", type=float, default=0.45, help='Rate per km')
    p.add_argument("--passengers", type=int, default=1, help='Extra passengers carried')
    a = p.parse_args()
    print(run(a))


if __name__ == "__main__":
    main()
