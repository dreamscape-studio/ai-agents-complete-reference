#!/usr/bin/env python3
"""Licence true-up cost when seat count exceeds the contracted amount

Usage: python3 seat_licence_trueup.py [--help] [options]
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
    extra=max(0,a.actual_seats-a.contracted_seats)
    cost=extra*a.seat_price_year*a.months_remaining/12
    return f"extra seats: {extra}\ntrue-up cost for remaining term: {cost:.2f}" 


def main():
    p = argparse.ArgumentParser(description='Licence true-up cost when seat count exceeds the contracted amount')
    p.add_argument("--contracted-seats", type=int, default=50, help='Contracted seats')
    p.add_argument("--actual-seats", type=int, default=63, help='Actual seats in use')
    p.add_argument("--seat-price-year", type=float, default=240.0, help='Price per seat per year')
    p.add_argument("--months-remaining", type=int, default=7, help='Months left in term')
    a = p.parse_args()
    print(run(a))


if __name__ == "__main__":
    main()
