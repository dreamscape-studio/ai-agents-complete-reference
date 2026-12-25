#!/usr/bin/env python3
# budget_50_30_20.py
# Source: original (written for this reference collection; not collected from an external project)
# Author: ai-agents-complete-reference contributors
# Licence: MIT
# Source URL: none (original work)
# Usage: python3 budget_50_30_20.py --help
# Safety: local only; no network, no deletion, no external commands, no secrets;
#         print-only, writes nothing.
"""Split take-home pay by the 50/30/20 rule.

Usage: python3 budget_50_30_20.py [--help] [options]
Runs with sensible demo defaults when called with no arguments.
Safety: offline, standard library only, print-only; no network, no
deletion, no secrets, and no writing outside stdout.
"""
import argparse


def run(a):
    return f"needs_50_percent: {a.monthly_income*0.5:.2f}\nwants_30_percent: {a.monthly_income*0.3:.2f}\nsavings_20_percent: {a.monthly_income*0.2:.2f}\nsavings_per_year: {a.monthly_income*0.2*12:.2f}"


def main():
    p = argparse.ArgumentParser(description='Split take-home pay by the 50/30/20 rule')
    p.add_argument("--monthly-income", type=float, default=4000, help='Monthly take-home income')
    a = p.parse_args()
    print(run(a))


if __name__ == "__main__":
    main()
