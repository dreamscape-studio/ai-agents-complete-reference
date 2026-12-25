#!/usr/bin/env python3
# renovation_cost_estimate.py
# Source: original (written for this reference collection; not collected from an external project)
# Author: ai-agents-complete-reference contributors
# Licence: MIT
# Source URL: none (original work)
# Usage: python3 renovation_cost_estimate.py --help
# Safety: local only; no network, no deletion, no external commands, no secrets;
#         print-only, writes nothing.
"""Renovation budget with contingency.

Usage: python3 renovation_cost_estimate.py [--help] [options]
Runs with sensible demo defaults when called with no arguments.
Safety: offline, standard library only, print-only; no network, no
deletion, no secrets, and no writing outside stdout.
"""
import argparse


def run(a):
    base=a.area_m2*a.cost_per_m2; total=base*(1+a.contingency_percent/100)
    return f"base_cost: {base:.2f}\ncontingency: {total-base:.2f}\ntotal_budget: {total:.2f}"


def main():
    p = argparse.ArgumentParser(description='Renovation budget with contingency')
    p.add_argument("--area-m2", type=float, default=85, help='Area to renovate m2')
    p.add_argument("--cost-per-m2", type=float, default=650, help='Cost per m2')
    p.add_argument("--contingency-percent", type=float, default=12, help='Contingency percent')
    a = p.parse_args()
    print(run(a))


if __name__ == "__main__":
    main()
