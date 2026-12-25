#!/usr/bin/env python3
# menu_price_cost_plus.py
# Source: original (written for this reference collection; not collected from an external project)
# Author: ai-agents-complete-reference contributors
# Licence: MIT
# Source URL: none (original work)
# Usage: python3 menu_price_cost_plus.py --help
# Safety: local only; no network, no deletion, no external commands, no secrets;
#         print-only, writes nothing.
"""Menu price from ingredient cost and target food-cost percent.

Usage: python3 menu_price_cost_plus.py [--help] [options]
Runs with sensible demo defaults when called with no arguments.
Safety: offline, standard library only, print-only; no network, no
deletion, no secrets, and no writing outside stdout.
"""
import argparse


def run(a):
    price=a.ingredient_cost/(a.target_percent/100)
    return f"menu_price_before_tax: {price:.2f}\nprice_with_tax: {price*(1+a.tax_percent/100):.2f}\ngross_profit: {price-a.ingredient_cost:.2f}"


def main():
    p = argparse.ArgumentParser(description='Menu price from ingredient cost and target food-cost percent')
    p.add_argument("--ingredient-cost", type=float, default=4.2, help='Ingredient cost per dish')
    p.add_argument("--target-percent", type=float, default=30, help='Target food cost percent')
    p.add_argument("--tax-percent", type=float, default=10, help='Tax percent')
    a = p.parse_args()
    print(run(a))


if __name__ == "__main__":
    main()
