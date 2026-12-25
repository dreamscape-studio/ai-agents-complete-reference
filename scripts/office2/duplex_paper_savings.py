#!/usr/bin/env python3
"""Paper and cost saved by duplex printing a document run

Usage: python3 duplex_paper_savings.py [--help] [options]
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
    duplex_pages=a.pages*a.duplex_percent/100
    sheets=a.pages-duplex_pages/2; saved=a.pages-sheets
    return f"sheets used: {sheets:.0f}\nsheets saved: {saved:.0f}\nmoney saved: {saved*a.sheet_cost:.2f}" 


def main():
    p = argparse.ArgumentParser(description='Paper and cost saved by duplex printing a document run')
    p.add_argument("--pages", type=int, default=2400, help='Pages printed')
    p.add_argument("--sheet-cost", type=float, default=0.012, help='Cost per sheet')
    p.add_argument("--duplex-percent", type=float, default=80.0, help='Share printed duplex')
    a = p.parse_args()
    print(run(a))


if __name__ == "__main__":
    main()
