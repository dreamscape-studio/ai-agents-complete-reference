#!/usr/bin/env python3
# stock_cover_weeks.py
# Source: original (written for this reference collection; not collected from an external project)
# Author: ai-agents-complete-reference contributors
# Licence: MIT
# Source URL: none (original work)
# Usage: python3 stock_cover_weeks.py --help
# Safety: local only; no network, no deletion, no external commands, no secrets;
#         print-only, writes nothing.
"""Weeks of stock cover at current sales rate.

Usage: python3 stock_cover_weeks.py [--help] [options]
Runs with sensible demo defaults when called with no arguments.
Safety: offline, standard library only, print-only; no network, no
deletion, no secrets, and no writing outside stdout.
"""
import argparse


def run(a):
    weeks=a.stock_units/a.weekly_sales
    return f"weeks_of_cover: {weeks:.1f}\ndays_of_cover: {weeks*7:.0f}"


def main():
    p = argparse.ArgumentParser(description='Weeks of stock cover at current sales rate')
    p.add_argument("--stock-units", type=int, default=3400, help='Units in stock')
    p.add_argument("--weekly-sales", type=float, default=420, help='Units sold per week')
    a = p.parse_args()
    print(run(a))


if __name__ == "__main__":
    main()
