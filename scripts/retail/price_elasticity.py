#!/usr/bin/env python3
# price_elasticity.py
# Source: original (written for this reference collection; not collected from an external project)
# Author: ai-agents-complete-reference contributors
# Licence: MIT
# Source URL: none (original work)
# Usage: python3 price_elasticity.py --help
# Safety: local only; no network, no deletion, no external commands, no secrets;
#         print-only, writes nothing.
"""Price elasticity of demand from two price points.

Usage: python3 price_elasticity.py [--help] [options]
Runs with sensible demo defaults when called with no arguments.
Safety: offline, standard library only, print-only; no network, no
deletion, no secrets, and no writing outside stdout.
"""
import argparse


def run(a):
    pct_q=(a.new_qty-a.old_qty)/a.old_qty*100; pct_p=(a.new_price-a.old_price)/a.old_price*100
    return f"quantity_change_percent: {pct_q:.1f}\nprice_change_percent: {pct_p:.1f}\nelasticity: {pct_q/pct_p:.2f}\nrevenue_change_percent: {(a.new_price*a.new_qty/(a.old_price*a.old_qty)-1)*100:+.1f}"


def main():
    p = argparse.ArgumentParser(description='Price elasticity of demand from two price points')
    p.add_argument("--old-price", type=float, default=20, help='Old price')
    p.add_argument("--new-price", type=float, default=24, help='New price')
    p.add_argument("--old-qty", type=float, default=1000, help='Old quantity')
    p.add_argument("--new-qty", type=float, default=860, help='New quantity')
    a = p.parse_args()
    print(run(a))


if __name__ == "__main__":
    main()
