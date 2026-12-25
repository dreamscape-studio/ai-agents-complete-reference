#!/usr/bin/env python3
# return_rate_cost.py
# Source: original (written for this reference collection; not collected from an external project)
# Author: ai-agents-complete-reference contributors
# Licence: MIT
# Source URL: none (original work)
# Usage: python3 return_rate_cost.py --help
# Safety: local only; no network, no deletion, no external commands, no secrets;
#         print-only, writes nothing.
"""Cost of returns at a given return rate.

Usage: python3 return_rate_cost.py [--help] [options]
Runs with sensible demo defaults when called with no arguments.
Safety: offline, standard library only, print-only; no network, no
deletion, no secrets, and no writing outside stdout.
"""
import argparse


def run(a):
    returns=a.orders*a.return_rate_percent/100
    return f"expected_returns: {returns:.0f}\nhandling_cost: {returns*a.cost_per_return:.2f}\nrefunded_revenue: {returns*a.avg_order_value:.2f}"


def main():
    p = argparse.ArgumentParser(description='Cost of returns at a given return rate')
    p.add_argument("--orders", type=int, default=5200, help='Orders')
    p.add_argument("--return-rate-percent", type=float, default=11, help='Return rate percent')
    p.add_argument("--cost-per-return", type=float, default=14, help='Handling cost per return')
    p.add_argument("--avg-order-value", type=float, default=68, help='Average order value')
    a = p.parse_args()
    print(run(a))


if __name__ == "__main__":
    main()
