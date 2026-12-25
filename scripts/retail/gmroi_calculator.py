#!/usr/bin/env python3
# gmroi_calculator.py
# Source: original (written for this reference collection; not collected from an external project)
# Author: ai-agents-complete-reference contributors
# Licence: MIT
# Source URL: none (original work)
# Usage: python3 gmroi_calculator.py --help
# Safety: local only; no network, no deletion, no external commands, no secrets;
#         print-only, writes nothing.
"""Gross margin return on inventory investment.

Usage: python3 gmroi_calculator.py [--help] [options]
Runs with sensible demo defaults when called with no arguments.
Safety: offline, standard library only, print-only; no network, no
deletion, no secrets, and no writing outside stdout.
"""
import argparse


def run(a):
    gmroi=a.gross_margin/a.avg_inventory_cost
    return f"gmroi: {gmroi:.2f}\nmeaning: {gmroi:.2f} margin dollars per inventory dollar"


def main():
    p = argparse.ArgumentParser(description='Gross margin return on inventory investment')
    p.add_argument("--gross-margin", type=float, default=420000, help='Gross margin dollars')
    p.add_argument("--avg-inventory-cost", type=float, default=260000, help='Average inventory at cost')
    a = p.parse_args()
    print(run(a))


if __name__ == "__main__":
    main()
