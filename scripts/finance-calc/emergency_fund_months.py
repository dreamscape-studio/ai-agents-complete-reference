#!/usr/bin/env python3
# emergency_fund_months.py
# Source: original (written for this reference collection; not collected from an external project)
# Author: ai-agents-complete-reference contributors
# Licence: MIT
# Source URL: none (original work)
# Usage: python3 emergency_fund_months.py --help
# Safety: local only; no network, no deletion, no external commands, no secrets;
#         print-only, writes nothing.
"""How many months of expenses savings cover.

Usage: python3 emergency_fund_months.py [--help] [options]
Runs with sensible demo defaults when called with no arguments.
Safety: offline, standard library only, print-only; no network, no
deletion, no secrets, and no writing outside stdout.
"""
import argparse


def run(a):
    months=a.savings/a.monthly_expenses
    return f"months_covered: {months:.2f}\ntarget_3_months: {3*a.monthly_expenses:.2f}\ntarget_6_months: {6*a.monthly_expenses:.2f}\nshortfall_to_6: {max(0,6*a.monthly_expenses-a.savings):.2f}"


def main():
    p = argparse.ArgumentParser(description='How many months of expenses savings cover')
    p.add_argument("--monthly-expenses", type=float, default=2000, help='Monthly essential expenses')
    p.add_argument("--savings", type=float, default=9000, help='Current emergency savings')
    a = p.parse_args()
    print(run(a))


if __name__ == "__main__":
    main()
