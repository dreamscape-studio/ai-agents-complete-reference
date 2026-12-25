#!/usr/bin/env python3
# milk_yield_herd.py
# Source: original (written for this reference collection; not collected from an external project)
# Author: ai-agents-complete-reference contributors
# Licence: MIT
# Source URL: none (original work)
# Usage: python3 milk_yield_herd.py --help
# Safety: local only; no network, no deletion, no external commands, no secrets;
#         print-only, writes nothing.
"""Herd milk output and revenue estimate.

Usage: python3 milk_yield_herd.py [--help] [options]
Runs with sensible demo defaults when called with no arguments.
Safety: offline, standard library only, print-only; no network, no
deletion, no secrets, and no writing outside stdout.
"""
import argparse


def run(a):
    daily=a.cows*a.litres_per_cow_day
    return f"litres_per_day: {daily:.0f}\nlitres_per_month: {daily*30:.0f}\nrevenue_per_day: {daily*a.price_per_litre:.2f}"


def main():
    p = argparse.ArgumentParser(description='Herd milk output and revenue estimate')
    p.add_argument("--cows", type=int, default=80, help='Milking cows')
    p.add_argument("--litres-per-cow-day", type=float, default=24, help='Litres per cow per day')
    p.add_argument("--price-per-litre", type=float, default=0.45, help='Milk price per litre')
    a = p.parse_args()
    print(run(a))


if __name__ == "__main__":
    main()
