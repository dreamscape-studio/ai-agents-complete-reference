#!/usr/bin/env python3
# cap_rate_property.py
# Source: original (written for this reference collection; not collected from an external project)
# Author: ai-agents-complete-reference contributors
# Licence: MIT
# Source URL: none (original work)
# Usage: python3 cap_rate_property.py --help
# Safety: local only; no network, no deletion, no external commands, no secrets;
#         print-only, writes nothing.
"""Capitalization rate from net operating income.

Usage: python3 cap_rate_property.py [--help] [options]
Runs with sensible demo defaults when called with no arguments.
Safety: offline, standard library only, print-only; no network, no
deletion, no secrets, and no writing outside stdout.
"""
import argparse


def run(a):
    noi=a.annual_rent-a.annual_expenses
    return f"net_operating_income: {noi:.2f}\ncap_rate_percent: {noi/a.price*100:.2f}"


def main():
    p = argparse.ArgumentParser(description='Capitalization rate from net operating income')
    p.add_argument("--annual-rent", type=float, default=28800, help='Annual rent')
    p.add_argument("--annual-expenses", type=float, default=8400, help='Annual operating expenses')
    p.add_argument("--price", type=float, default=340000, help='Property price')
    a = p.parse_args()
    print(run(a))


if __name__ == "__main__":
    main()
