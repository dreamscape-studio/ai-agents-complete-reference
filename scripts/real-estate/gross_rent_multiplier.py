#!/usr/bin/env python3
# gross_rent_multiplier.py
# Source: original (written for this reference collection; not collected from an external project)
# Author: ai-agents-complete-reference contributors
# Licence: MIT
# Source URL: none (original work)
# Usage: python3 gross_rent_multiplier.py --help
# Safety: local only; no network, no deletion, no external commands, no secrets;
#         print-only, writes nothing.
"""Gross rent multiplier and gross yield.

Usage: python3 gross_rent_multiplier.py [--help] [options]
Runs with sensible demo defaults when called with no arguments.
Safety: offline, standard library only, print-only; no network, no
deletion, no secrets, and no writing outside stdout.
"""
import argparse


def run(a):
    return f"gross_rent_multiplier: {a.price/a.annual_rent:.2f}\ngross_yield_percent: {a.annual_rent/a.price*100:.2f}\nmonthly_rent: {a.annual_rent/12:.2f}"


def main():
    p = argparse.ArgumentParser(description='Gross rent multiplier and gross yield')
    p.add_argument("--price", type=float, default=340000, help='Property price')
    p.add_argument("--annual-rent", type=float, default=28800, help='Annual rent')
    a = p.parse_args()
    print(run(a))


if __name__ == "__main__":
    main()
