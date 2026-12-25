#!/usr/bin/env python3
# safety_stock.py
# Source: original (written for this reference collection; not collected from an external project)
# Author: ai-agents-complete-reference contributors
# Licence: MIT
# Source URL: none (original work)
# Usage: python3 safety_stock.py --help
# Safety: local only; no network, no deletion, no external commands, no secrets;
#         print-only, writes nothing.
"""Safety stock from demand variability and service factor.

Usage: python3 safety_stock.py [--help] [options]
Runs with sensible demo defaults when called with no arguments.
Safety: offline, standard library only, print-only; no network, no
deletion, no secrets, and no writing outside stdout.
"""
import argparse


def run(a):
    import math
    ss=a.z*a.demand_std*math.sqrt(a.lead_days)
    return f"safety_stock_units: {ss:.0f}\ncover_days: {ss/a.daily_demand:.1f}"


def main():
    p = argparse.ArgumentParser(description='Safety stock from demand variability and service factor')
    p.add_argument("--daily-demand", type=float, default=45, help='Average daily demand')
    p.add_argument("--demand-std", type=float, default=9, help='Daily demand standard deviation')
    p.add_argument("--lead-days", type=float, default=7, help='Lead time days')
    p.add_argument("--z", type=float, default=1.65, help='Service factor z, 1.65 is about 95 percent')
    a = p.parse_args()
    print(run(a))


if __name__ == "__main__":
    main()
