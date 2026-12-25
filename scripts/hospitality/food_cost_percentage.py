#!/usr/bin/env python3
# food_cost_percentage.py
# Source: original (written for this reference collection; not collected from an external project)
# Author: ai-agents-complete-reference contributors
# Licence: MIT
# Source URL: none (original work)
# Usage: python3 food_cost_percentage.py --help
# Safety: local only; no network, no deletion, no external commands, no secrets;
#         print-only, writes nothing.
"""Food cost percentage and gross profit per cover.

Usage: python3 food_cost_percentage.py [--help] [options]
Runs with sensible demo defaults when called with no arguments.
Safety: offline, standard library only, print-only; no network, no
deletion, no secrets, and no writing outside stdout.
"""
import argparse


def run(a):
    pct=a.food_cost/a.food_sales*100
    return f"food_cost_percent: {pct:.1f}\nsales_per_cover: {a.food_sales/a.covers:.2f}\ngross_profit_per_cover: {(a.food_sales-a.food_cost)/a.covers:.2f}"


def main():
    p = argparse.ArgumentParser(description='Food cost percentage and gross profit per cover')
    p.add_argument("--food-cost", type=float, default=8200, help='Food cost for period')
    p.add_argument("--food-sales", type=float, default=26000, help='Food sales for period')
    p.add_argument("--covers", type=int, default=1400, help='Covers served')
    a = p.parse_args()
    print(run(a))


if __name__ == "__main__":
    main()
