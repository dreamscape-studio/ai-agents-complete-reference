#!/usr/bin/env python3
# inflation_adjusted_value.py
# Source: original (written for this reference collection; not collected from an external project)
# Author: ai-agents-complete-reference contributors
# Licence: MIT
# Source URL: none (original work)
# Usage: python3 inflation_adjusted_value.py --help
# Safety: local only; no network, no deletion, no external commands, no secrets;
#         print-only, writes nothing.
"""What an amount must grow to, and its real value, under inflation.

Usage: python3 inflation_adjusted_value.py [--help] [options]
Runs with sensible demo defaults when called with no arguments.
Safety: offline, standard library only, print-only; no network, no
deletion, no secrets, and no writing outside stdout.
"""
import argparse


def run(a):
    future=a.amount*(1+a.inflation/100)**a.years; real=a.amount/(1+a.inflation/100)**a.years
    return f"needed_in_future_to_match: {future:.2f}\nreal_value_if_kept_as_cash: {real:.2f}\npurchasing_power_lost_percent: {(1-real/a.amount)*100:.1f}"


def main():
    p = argparse.ArgumentParser(description='What an amount must grow to, and its real value, under inflation')
    p.add_argument("--amount", type=float, default=10000, help='Amount today')
    p.add_argument("--inflation", type=float, default=3, help='Annual inflation percent')
    p.add_argument("--years", type=float, default=10, help='Years')
    a = p.parse_args()
    print(run(a))


if __name__ == "__main__":
    main()
