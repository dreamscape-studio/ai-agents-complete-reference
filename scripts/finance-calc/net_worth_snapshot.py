#!/usr/bin/env python3
# net_worth_snapshot.py
# Source: original (written for this reference collection; not collected from an external project)
# Author: ai-agents-complete-reference contributors
# Licence: MIT
# Source URL: none (original work)
# Usage: python3 net_worth_snapshot.py --help
# Safety: local only; no network, no deletion, no external commands, no secrets;
#         print-only, writes nothing.
"""Net worth and debt ratios from assets and liabilities.

Usage: python3 net_worth_snapshot.py [--help] [options]
Runs with sensible demo defaults when called with no arguments.
Safety: offline, standard library only, print-only; no network, no
deletion, no secrets, and no writing outside stdout.
"""
import argparse


def run(a):
    net=a.assets-a.liabilities
    return f"net_worth: {net:.2f}\ndebt_to_assets_percent: {a.liabilities/a.assets*100:.1f}\nliabilities_in_months_of_income: {a.liabilities/a.monthly_income:.1f}"


def main():
    p = argparse.ArgumentParser(description='Net worth and debt ratios from assets and liabilities')
    p.add_argument("--assets", type=float, default=80000, help='Total assets')
    p.add_argument("--liabilities", type=float, default=25000, help='Total liabilities')
    p.add_argument("--monthly-income", type=float, default=4000, help='Monthly income')
    a = p.parse_args()
    print(run(a))


if __name__ == "__main__":
    main()
