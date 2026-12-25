#!/usr/bin/env python3
# price_per_square_meter.py
# Source: original (written for this reference collection; not collected from an external project)
# Author: ai-agents-complete-reference contributors
# Licence: MIT
# Source URL: none (original work)
# Usage: python3 price_per_square_meter.py --help
# Safety: local only; no network, no deletion, no external commands, no secrets;
#         print-only, writes nothing.
"""Price per square metre and comparison to area average.

Usage: python3 price_per_square_meter.py [--help] [options]
Runs with sensible demo defaults when called with no arguments.
Safety: offline, standard library only, print-only; no network, no
deletion, no secrets, and no writing outside stdout.
"""
import argparse


def run(a):
    ppsm=a.price/a.area_m2
    return f"price_per_m2: {ppsm:.2f}\nvs_area_average_percent: {(ppsm/a.area_average-1)*100:+.1f}"


def main():
    p = argparse.ArgumentParser(description='Price per square metre and comparison to area average')
    p.add_argument("--price", type=float, default=340000, help='Property price')
    p.add_argument("--area-m2", type=float, default=118, help='Floor area m2')
    p.add_argument("--area-average", type=float, default=2650, help='Area average price per m2')
    a = p.parse_args()
    print(run(a))


if __name__ == "__main__":
    main()
