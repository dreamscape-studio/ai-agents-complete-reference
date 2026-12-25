#!/usr/bin/env python3
"""Gross margin return on inventory investment (GMROI)

Usage: python3 gmroi_inventory_return.py [--help] [options]
Runs with sensible demo defaults when called with no arguments.
Source: original
Licence: MIT
Safety: offline, standard library only, print-only; no network, no
deletion, no secrets, and no writing outside stdout.
"""
import argparse
import math
import re
import statistics
from collections import Counter
from datetime import date, timedelta


def run(a):
    gmroi=a.gross_margin/a.avg_inventory_cost
    return f"GMROI: {gmroi:.4f} (every 1.00 in stock returns {gmroi:.2f} margin)" 


def main():
    p = argparse.ArgumentParser(description='Gross margin return on inventory investment (GMROI)')
    p.add_argument("--gross-margin", type=float, default=180000.0, help='Annual gross margin')
    p.add_argument("--avg-inventory-cost", type=float, default=90000.0, help='Average inventory at cost')
    a = p.parse_args()
    print(run(a))


if __name__ == "__main__":
    main()
