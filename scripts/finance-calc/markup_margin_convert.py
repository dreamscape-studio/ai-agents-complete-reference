#!/usr/bin/env python3
# markup_margin_convert.py
# Source: original (written for this reference collection; not collected from an external project)
# Author: ai-agents-complete-reference contributors
# Licence: MIT
# Source URL: none (original work)
# Usage: python3 markup_margin_convert.py --help
# Safety: local only; no network, no deletion, no external commands, no secrets;
#         print-only, writes nothing.
"""Markup and gross margin from cost and price.

Usage: python3 markup_margin_convert.py [--help] [options]
Runs with sensible demo defaults when called with no arguments.
Safety: offline, standard library only, print-only; no network, no
deletion, no secrets, and no writing outside stdout.
"""
import argparse


def run(a):
    profit=a.price-a.cost
    return f"profit_per_unit: {profit:.2f}\nmarkup_percent: {profit/a.cost*100:.1f}\ngross_margin_percent: {profit/a.price*100:.1f}"


def main():
    p = argparse.ArgumentParser(description='Markup and gross margin from cost and price')
    p.add_argument("--cost", type=float, default=60, help='Unit cost')
    p.add_argument("--price", type=float, default=100, help='Selling price')
    a = p.parse_args()
    print(run(a))


if __name__ == "__main__":
    main()
