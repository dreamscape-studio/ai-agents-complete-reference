#!/usr/bin/env python3
# hotel_nights_cost_tax.py
# Source: original (written for this reference collection; not collected from an external project)
# Author: ai-agents-complete-reference contributors
# Licence: MIT
# Source URL: none (original work)
# Usage: python3 hotel_nights_cost_tax.py --help
# Safety: local only; no network, no deletion, no external commands, no secrets;
#         print-only, writes nothing.
"""Hotel stay cost with taxes and fees.

Usage: python3 hotel_nights_cost_tax.py [--help] [options]
Runs with sensible demo defaults when called with no arguments.
Safety: offline, standard library only, print-only; no network, no
deletion, no secrets, and no writing outside stdout.
"""
import argparse


def run(a):
    subtotal=(a.nightly_rate+a.resort_fee)*a.nights; tax=a.nightly_rate*a.nights*a.tax_percent/100
    return f"subtotal: {subtotal:.2f}\ntax: {tax:.2f}\ntotal: {subtotal+tax:.2f}\neffective_per_night: {(subtotal+tax)/a.nights:.2f}"


def main():
    p = argparse.ArgumentParser(description='Hotel stay cost with taxes and fees')
    p.add_argument("--nightly-rate", type=float, default=120, help='Nightly rate')
    p.add_argument("--nights", type=int, default=5, help='Nights')
    p.add_argument("--tax-percent", type=float, default=12, help='Tax percent')
    p.add_argument("--resort-fee", type=float, default=15, help='Per-night fee')
    a = p.parse_args()
    print(run(a))


if __name__ == "__main__":
    main()
