#!/usr/bin/env python3
# debt_payoff_months.py
# Source: original (written for this reference collection; not collected from an external project)
# Author: ai-agents-complete-reference contributors
# Licence: MIT
# Source URL: none (original work)
# Usage: python3 debt_payoff_months.py --help
# Safety: local only; no network, no deletion, no external commands, no secrets;
#         print-only, writes nothing.
"""Months and interest to clear a debt at a fixed payment.

Usage: python3 debt_payoff_months.py [--help] [options]
Runs with sensible demo defaults when called with no arguments.
Safety: offline, standard library only, print-only; no network, no
deletion, no secrets, and no writing outside stdout.
"""
import argparse


def run(a):
    bal,total,months=a.balance,0.0,0
    while bal>0 and months<1200:
        interest=bal*a.apr/100/12; total+=interest
        if a.payment<=interest: return "payment does not cover monthly interest; debt never clears"
        bal+=interest-a.payment; months+=1
    return f"months_to_clear: {months}\ntotal_interest: {total:.2f}\ntotal_paid: {a.balance+total:.2f}"


def main():
    p = argparse.ArgumentParser(description='Months and interest to clear a debt at a fixed payment')
    p.add_argument("--balance", type=float, default=5000, help='Debt balance')
    p.add_argument("--apr", type=float, default=18, help='Annual rate percent')
    p.add_argument("--payment", type=float, default=200, help='Monthly payment')
    a = p.parse_args()
    print(run(a))


if __name__ == "__main__":
    main()
