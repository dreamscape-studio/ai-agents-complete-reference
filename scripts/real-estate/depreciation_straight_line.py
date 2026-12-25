#!/usr/bin/env python3
# depreciation_straight_line.py
# Source: original (written for this reference collection; not collected from an external project)
# Author: ai-agents-complete-reference contributors
# Licence: MIT
# Source URL: none (original work)
# Usage: python3 depreciation_straight_line.py --help
# Safety: local only; no network, no deletion, no external commands, no secrets;
#         print-only, writes nothing.
"""Straight-line depreciation schedule summary.

Usage: python3 depreciation_straight_line.py [--help] [options]
Runs with sensible demo defaults when called with no arguments.
Safety: offline, standard library only, print-only; no network, no
deletion, no secrets, and no writing outside stdout.
"""
import argparse


def run(a):
    annual=a.building_value/a.years
    return f"annual_depreciation: {annual:.2f}\nmonthly_depreciation: {annual/12:.2f}\nvalue_after_10_years: {a.building_value-annual*10:.2f}"


def main():
    p = argparse.ArgumentParser(description='Straight-line depreciation schedule summary')
    p.add_argument("--building-value", type=float, default=260000, help='Depreciable building value')
    p.add_argument("--years", type=float, default=27.5, help='Depreciation years')
    a = p.parse_args()
    print(run(a))


if __name__ == "__main__":
    main()
