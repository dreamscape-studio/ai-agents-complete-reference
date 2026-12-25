#!/usr/bin/env python3
# basket_average_value.py
# Source: original (written for this reference collection; not collected from an external project)
# Author: ai-agents-complete-reference contributors
# Licence: MIT
# Source URL: none (original work)
# Usage: python3 basket_average_value.py --help
# Safety: local only; no network, no deletion, no external commands, no secrets;
#         print-only, writes nothing.
"""Average basket value and items per basket.

Usage: python3 basket_average_value.py [--help] [options]
Runs with sensible demo defaults when called with no arguments.
Safety: offline, standard library only, print-only; no network, no
deletion, no secrets, and no writing outside stdout.
"""
import argparse


def run(a):
    return f"average_basket_value: {a.revenue/a.transactions:.2f}\nitems_per_basket: {a.items_sold/a.transactions:.2f}\naverage_item_price: {a.revenue/a.items_sold:.2f}"


def main():
    p = argparse.ArgumentParser(description='Average basket value and items per basket')
    p.add_argument("--revenue", type=float, default=48600, help='Revenue for period')
    p.add_argument("--transactions", type=int, default=1620, help='Transactions')
    p.add_argument("--items-sold", type=int, default=5346, help='Items sold')
    a = p.parse_args()
    print(run(a))


if __name__ == "__main__":
    main()
