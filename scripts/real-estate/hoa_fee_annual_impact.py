#!/usr/bin/env python3
# hoa_fee_annual_impact.py
# Source: original (written for this reference collection; not collected from an external project)
# Author: ai-agents-complete-reference contributors
# Licence: MIT
# Source URL: none (original work)
# Usage: python3 hoa_fee_annual_impact.py --help
# Safety: local only; no network, no deletion, no external commands, no secrets;
#         print-only, writes nothing.
"""Homeowner association fees over a holding period.

Usage: python3 hoa_fee_annual_impact.py [--help] [options]
Runs with sensible demo defaults when called with no arguments.
Safety: offline, standard library only, print-only; no network, no
deletion, no secrets, and no writing outside stdout.
"""
import argparse


def run(a):
    total=0.0; fee=a.monthly_fee*12
    for _ in range(int(a.years)):
        total+=fee; fee*=1+a.annual_increase/100
    return f"first_year_fees: {a.monthly_fee*12:.2f}\ntotal_over_period: {total:.2f}"


def main():
    p = argparse.ArgumentParser(description='Homeowner association fees over a holding period')
    p.add_argument("--monthly-fee", type=float, default=240, help='Monthly HOA fee')
    p.add_argument("--years", type=float, default=7, help='Years held')
    p.add_argument("--annual-increase", type=float, default=3, help='Annual increase percent')
    a = p.parse_args()
    print(run(a))


if __name__ == "__main__":
    main()
