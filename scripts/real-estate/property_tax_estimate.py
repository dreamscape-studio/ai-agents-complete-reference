#!/usr/bin/env python3
# property_tax_estimate.py
# Source: original (written for this reference collection; not collected from an external project)
# Author: ai-agents-complete-reference contributors
# Licence: MIT
# Source URL: none (original work)
# Usage: python3 property_tax_estimate.py --help
# Safety: local only; no network, no deletion, no external commands, no secrets;
#         print-only, writes nothing.
"""Annual and monthly property tax estimate.

Usage: python3 property_tax_estimate.py [--help] [options]
Runs with sensible demo defaults when called with no arguments.
Safety: offline, standard library only, print-only; no network, no
deletion, no secrets, and no writing outside stdout.
"""
import argparse


def run(a):
    taxable=max(0.0,a.assessed_value-a.exemption); tax=taxable*a.tax_rate_percent/100
    return f"taxable_value: {taxable:.2f}\nannual_tax: {tax:.2f}\nmonthly_tax: {tax/12:.2f}"


def main():
    p = argparse.ArgumentParser(description='Annual and monthly property tax estimate')
    p.add_argument("--assessed-value", type=float, default=320000, help='Assessed value')
    p.add_argument("--tax-rate-percent", type=float, default=1.1, help='Tax rate percent')
    p.add_argument("--exemption", type=float, default=25000, help='Exempt amount')
    a = p.parse_args()
    print(run(a))


if __name__ == "__main__":
    main()
