#!/usr/bin/env python3
"""Cost per page from toner price and rated yield at real coverage

Usage: python3 printer_toner_yield_cost.py [--help] [options]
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
    real_yield=a.rated_yield*5/a.coverage_percent
    return f"real yield pages: {real_yield:.0f}\ncost per page: {a.cartridge_price/real_yield:.4f}" 


def main():
    p = argparse.ArgumentParser(description='Cost per page from toner price and rated yield at real coverage')
    p.add_argument("--cartridge-price", type=float, default=90.0, help='Cartridge price')
    p.add_argument("--rated-yield", type=int, default=3000, help='Rated pages at 5% coverage')
    p.add_argument("--coverage-percent", type=float, default=8.0, help='Actual coverage percent')
    a = p.parse_args()
    print(run(a))


if __name__ == "__main__":
    main()
