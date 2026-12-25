#!/usr/bin/env python3
# inventory_shrinkage.py
# Source: original (written for this reference collection; not collected from an external project)
# Author: ai-agents-complete-reference contributors
# Licence: MIT
# Source URL: none (original work)
# Usage: python3 inventory_shrinkage.py --help
# Safety: local only; no network, no deletion, no external commands, no secrets;
#         print-only, writes nothing.
"""Inventory shrinkage rate and value lost.

Usage: python3 inventory_shrinkage.py [--help] [options]
Runs with sensible demo defaults when called with no arguments.
Safety: offline, standard library only, print-only; no network, no
deletion, no secrets, and no writing outside stdout.
"""
import argparse


def run(a):
    loss=a.book_inventory-a.counted_inventory
    return f"shrinkage_value: {loss:.2f}\nshrinkage_percent_of_sales: {loss/a.sales*100:.2f}\nshrinkage_percent_of_inventory: {loss/a.book_inventory*100:.2f}"


def main():
    p = argparse.ArgumentParser(description='Inventory shrinkage rate and value lost')
    p.add_argument("--book-inventory", type=float, default=250000, help='Book inventory value')
    p.add_argument("--counted-inventory", type=float, default=241500, help='Counted inventory value')
    p.add_argument("--sales", type=float, default=1800000, help='Sales for period')
    a = p.parse_args()
    print(run(a))


if __name__ == "__main__":
    main()
