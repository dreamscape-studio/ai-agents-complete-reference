#!/usr/bin/env python3
# credit_card_minimum_cost.py
# Source: original (written for this reference collection; not collected from an external project)
# Author: ai-agents-complete-reference contributors
# Licence: MIT
# Source URL: none (original work)
# Usage: python3 credit_card_minimum_cost.py --help
# Safety: local only; no network, no deletion, no external commands, no secrets;
#         print-only, writes nothing.
"""Cost of paying only the percentage minimum on a card.

Usage: python3 credit_card_minimum_cost.py [--help] [options]
Runs with sensible demo defaults when called with no arguments.
Safety: offline, standard library only, print-only; no network, no
deletion, no secrets, and no writing outside stdout.
"""
import argparse


def run(a):
    bal,total,months=a.balance,0.0,0
    while bal>0.01 and months<1200:
        interest=bal*a.apr/100/12; total+=interest; bal+=interest
        pay=min(bal,max(25.0,bal*a.min_percent/100)); bal-=pay; months+=1
    return f"months_to_clear: {months}\ntotal_interest: {total:.2f}\ntotal_paid: {a.balance+total:.2f}"


def main():
    p = argparse.ArgumentParser(description='Cost of paying only the percentage minimum on a card')
    p.add_argument("--balance", type=float, default=3000, help='Card balance')
    p.add_argument("--apr", type=float, default=22, help='Annual rate percent')
    p.add_argument("--min-percent", type=float, default=3, help='Minimum payment percent of balance')
    a = p.parse_args()
    print(run(a))


if __name__ == "__main__":
    main()
