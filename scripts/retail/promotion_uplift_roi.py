#!/usr/bin/env python3
# promotion_uplift_roi.py
# Source: original (written for this reference collection; not collected from an external project)
# Author: ai-agents-complete-reference contributors
# Licence: MIT
# Source URL: none (original work)
# Usage: python3 promotion_uplift_roi.py --help
# Safety: local only; no network, no deletion, no external commands, no secrets;
#         print-only, writes nothing.
"""Promotion uplift and return on promotion spend.

Usage: python3 promotion_uplift_roi.py [--help] [options]
Runs with sensible demo defaults when called with no arguments.
Safety: offline, standard library only, print-only; no network, no
deletion, no secrets, and no writing outside stdout.
"""
import argparse


def run(a):
    uplift=a.promo_sales-a.baseline_sales; profit=uplift*a.margin_percent/100-a.promo_cost
    return f"sales_uplift: {uplift:.2f}\nuplift_percent: {uplift/a.baseline_sales*100:.1f}\nincremental_profit_after_cost: {profit:.2f}\nroi_percent: {profit/a.promo_cost*100:.0f}"


def main():
    p = argparse.ArgumentParser(description='Promotion uplift and return on promotion spend')
    p.add_argument("--baseline-sales", type=float, default=30000, help='Baseline sales')
    p.add_argument("--promo-sales", type=float, default=41500, help='Sales during promotion')
    p.add_argument("--promo-cost", type=float, default=3200, help='Promotion cost')
    p.add_argument("--margin-percent", type=float, default=38, help='Gross margin percent')
    a = p.parse_args()
    print(run(a))


if __name__ == "__main__":
    main()
