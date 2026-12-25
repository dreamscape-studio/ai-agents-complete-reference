#!/usr/bin/env python3
# travel_insurance_estimate.py
# Source: original (written for this reference collection; not collected from an external project)
# Author: ai-agents-complete-reference contributors
# Licence: MIT
# Source URL: none (original work)
# Usage: python3 travel_insurance_estimate.py --help
# Safety: local only; no network, no deletion, no external commands, no secrets;
#         print-only, writes nothing.
"""Travel insurance estimate from trip cost and days.

Usage: python3 travel_insurance_estimate.py [--help] [options]
Runs with sensible demo defaults when called with no arguments.
Safety: offline, standard library only, print-only; no network, no
deletion, no secrets, and no writing outside stdout.
"""
import argparse


def run(a):
    premium=a.trip_cost*a.rate_percent/100
    return f"estimated_premium: {premium:.2f}\nper_day: {premium/a.days:.2f}"


def main():
    p = argparse.ArgumentParser(description='Travel insurance estimate from trip cost and days')
    p.add_argument("--trip-cost", type=float, default=2400, help='Prepaid trip cost')
    p.add_argument("--days", type=int, default=8, help='Trip days')
    p.add_argument("--rate-percent", type=float, default=5, help='Premium as percent of trip cost')
    a = p.parse_args()
    print(run(a))


if __name__ == "__main__":
    main()
