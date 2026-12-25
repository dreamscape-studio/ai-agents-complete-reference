#!/usr/bin/env python3
# inventory_turnover.py
# Source: original (written for this reference collection; not collected from an external project)
# Author: ai-agents-complete-reference contributors
# Licence: MIT
# Source URL: none (original work)
# Usage: python3 inventory_turnover.py --help
# Safety: local only; no network, no deletion, no external commands, no secrets;
#         print-only, writes nothing.
"""Inventory turnover and days of stock on hand.

Usage: python3 inventory_turnover.py [--help] [options]
Runs with sensible demo defaults when called with no arguments.
Safety: offline, standard library only, print-only; no network, no
deletion, no secrets, and no writing outside stdout.
"""
import argparse


def run(a):
    turns=a.cogs/a.avg_inventory
    return f"turnover_per_year: {turns:.2f}\ndays_of_stock: {365/turns:.0f}\nweeks_of_stock: {52/turns:.1f}"


def main():
    p = argparse.ArgumentParser(description='Inventory turnover and days of stock on hand')
    p.add_argument("--cogs", type=float, default=480000, help='Annual cost of goods sold')
    p.add_argument("--avg-inventory", type=float, default=80000, help='Average inventory value')
    a = p.parse_args()
    print(run(a))


if __name__ == "__main__":
    main()
