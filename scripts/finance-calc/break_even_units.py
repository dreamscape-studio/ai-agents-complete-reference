#!/usr/bin/env python3
# break_even_units.py
# Source: original (written for this reference collection; not collected from an external project)
# Author: ai-agents-complete-reference contributors
# Licence: MIT
# Source URL: none (original work)
# Usage: python3 break_even_units.py --help
# Safety: local only; no network, no deletion, no external commands, no secrets;
#         print-only, writes nothing.
"""Units needed to cover fixed costs.

Usage: python3 break_even_units.py [--help] [options]
Runs with sensible demo defaults when called with no arguments.
Safety: offline, standard library only, print-only; no network, no
deletion, no secrets, and no writing outside stdout.
"""
import argparse


def run(a):
    import math
    margin=a.price-a.variable_cost; units=a.fixed_costs/margin
    return f"contribution_per_unit: {margin:.2f}\nbreak_even_units_exact: {units:.2f}\nbreak_even_units_rounded_up: {math.ceil(units)}\nrevenue_at_break_even: {math.ceil(units)*a.price:.2f}"


def main():
    p = argparse.ArgumentParser(description='Units needed to cover fixed costs')
    p.add_argument("--fixed-costs", type=float, default=12000, help='Fixed costs')
    p.add_argument("--price", type=float, default=50, help='Price per unit')
    p.add_argument("--variable-cost", type=float, default=30, help='Variable cost per unit')
    a = p.parse_args()
    print(run(a))


if __name__ == "__main__":
    main()
