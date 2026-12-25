#!/usr/bin/env python3
# reorder_point.py
# Source: original (written for this reference collection; not collected from an external project)
# Author: ai-agents-complete-reference contributors
# Licence: MIT
# Source URL: none (original work)
# Usage: python3 reorder_point.py --help
# Safety: local only; no network, no deletion, no external commands, no secrets;
#         print-only, writes nothing.
"""Reorder point from daily demand, lead time and safety stock.

Usage: python3 reorder_point.py [--help] [options]
Runs with sensible demo defaults when called with no arguments.
Safety: offline, standard library only, print-only; no network, no
deletion, no secrets, and no writing outside stdout.
"""
import argparse


def run(a):
    rop=a.daily_demand*a.lead_days+a.safety_stock
    return f"demand_during_lead_time: {a.daily_demand*a.lead_days:.0f}\nreorder_point_units: {rop:.0f}"


def main():
    p = argparse.ArgumentParser(description='Reorder point from daily demand, lead time and safety stock')
    p.add_argument("--daily-demand", type=float, default=45, help='Units sold per day')
    p.add_argument("--lead-days", type=float, default=7, help='Supplier lead time days')
    p.add_argument("--safety-stock", type=float, default=120, help='Safety stock units')
    a = p.parse_args()
    print(run(a))


if __name__ == "__main__":
    main()
