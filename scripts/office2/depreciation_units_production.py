#!/usr/bin/env python3
"""Depreciation by units of production for a machine

Usage: python3 depreciation_units_production.py [--help] [options]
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
    rate=(a.cost-a.salvage)/a.lifetime_units; charge=rate*a.units_this_year
    return f"depreciation per unit: {rate:.4f}\nthis year charge: {charge:.2f}\nremaining depreciable: {a.cost-a.salvage-charge:.2f}" 


def main():
    p = argparse.ArgumentParser(description='Depreciation by units of production for a machine')
    p.add_argument("--cost", type=float, default=120000.0, help='Machine cost')
    p.add_argument("--salvage", type=float, default=10000.0, help='Salvage value')
    p.add_argument("--lifetime-units", type=float, default=500000.0, help='Expected lifetime units')
    p.add_argument("--units-this-year", type=float, default=62000.0, help='Units produced this year')
    a = p.parse_args()
    print(run(a))


if __name__ == "__main__":
    main()
