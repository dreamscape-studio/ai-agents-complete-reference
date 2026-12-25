#!/usr/bin/env python3
# eoq_order_quantity.py
# Source: original (written for this reference collection; not collected from an external project)
# Author: ai-agents-complete-reference contributors
# Licence: MIT
# Source URL: none (original work)
# Usage: python3 eoq_order_quantity.py --help
# Safety: local only; no network, no deletion, no external commands, no secrets;
#         print-only, writes nothing.
"""Economic order quantity for replenishment.

Usage: python3 eoq_order_quantity.py [--help] [options]
Runs with sensible demo defaults when called with no arguments.
Safety: offline, standard library only, print-only; no network, no
deletion, no secrets, and no writing outside stdout.
"""
import argparse


def run(a):
    import math
    eoq=math.sqrt(2*a.annual_demand*a.order_cost/a.holding_cost)
    return f"eoq_units: {eoq:.0f}\norders_per_year: {a.annual_demand/eoq:.1f}\ndays_between_orders: {365/(a.annual_demand/eoq):.0f}"


def main():
    p = argparse.ArgumentParser(description='Economic order quantity for replenishment')
    p.add_argument("--annual-demand", type=float, default=12000, help='Annual demand units')
    p.add_argument("--order-cost", type=float, default=65, help='Cost per order')
    p.add_argument("--holding-cost", type=float, default=2.4, help='Holding cost per unit per year')
    a = p.parse_args()
    print(run(a))


if __name__ == "__main__":
    main()
