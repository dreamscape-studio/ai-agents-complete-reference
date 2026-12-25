#!/usr/bin/env python3
# mortgage_affordability_ratio.py
# Source: original (written for this reference collection; not collected from an external project)
# Author: ai-agents-complete-reference contributors
# Licence: MIT
# Source URL: none (original work)
# Usage: python3 mortgage_affordability_ratio.py --help
# Safety: local only; no network, no deletion, no external commands, no secrets;
#         print-only, writes nothing.
"""Housing payment ratios against income (28/36 rule).

Usage: python3 mortgage_affordability_ratio.py [--help] [options]
Runs with sensible demo defaults when called with no arguments.
Safety: offline, standard library only, print-only; no network, no
deletion, no secrets, and no writing outside stdout.
"""
import argparse


def run(a):
    front=a.monthly_payment/a.monthly_income*100; back=(a.monthly_payment+a.other_debts)/a.monthly_income*100
    return f"front_end_ratio_percent: {front:.1f}\nback_end_ratio_percent: {back:.1f}\nwithin_28_36: {front<=28 and back<=36}"


def main():
    p = argparse.ArgumentParser(description='Housing payment ratios against income (28/36 rule)')
    p.add_argument("--monthly-payment", type=float, default=1450, help='Monthly housing payment')
    p.add_argument("--monthly-income", type=float, default=5200, help='Gross monthly income')
    p.add_argument("--other-debts", type=float, default=420, help='Other monthly debts')
    a = p.parse_args()
    print(run(a))


if __name__ == "__main__":
    main()
