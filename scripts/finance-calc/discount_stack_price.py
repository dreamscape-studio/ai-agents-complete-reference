#!/usr/bin/env python3
# discount_stack_price.py
# Source: original (written for this reference collection; not collected from an external project)
# Author: ai-agents-complete-reference contributors
# Licence: MIT
# Source URL: none (original work)
# Usage: python3 discount_stack_price.py --help
# Safety: local only; no network, no deletion, no external commands, no secrets;
#         print-only, writes nothing.
"""Final price after two stacked discounts plus tax.

Usage: python3 discount_stack_price.py [--help] [options]
Runs with sensible demo defaults when called with no arguments.
Safety: offline, standard library only, print-only; no network, no
deletion, no secrets, and no writing outside stdout.
"""
import argparse


def run(a):
    after=a.price*(1-a.discount1/100)*(1-a.discount2/100); final=after*(1+a.tax/100)
    return f"after_discounts: {after:.2f}\neffective_discount_percent: {(1-after/a.price)*100:.1f}\nfinal_with_tax: {final:.2f}"


def main():
    p = argparse.ArgumentParser(description='Final price after two stacked discounts plus tax')
    p.add_argument("--price", type=float, default=200, help='List price')
    p.add_argument("--discount1", type=float, default=20, help='First discount percent')
    p.add_argument("--discount2", type=float, default=10, help='Second discount percent')
    p.add_argument("--tax", type=float, default=8, help='Tax percent')
    a = p.parse_args()
    print(run(a))


if __name__ == "__main__":
    main()
