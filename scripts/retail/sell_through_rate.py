#!/usr/bin/env python3
# sell_through_rate.py
# Source: original (written for this reference collection; not collected from an external project)
# Author: ai-agents-complete-reference contributors
# Licence: MIT
# Source URL: none (original work)
# Usage: python3 sell_through_rate.py --help
# Safety: local only; no network, no deletion, no external commands, no secrets;
#         print-only, writes nothing.
"""Sell-through rate and remaining stock weeks.

Usage: python3 sell_through_rate.py [--help] [options]
Runs with sensible demo defaults when called with no arguments.
Safety: offline, standard library only, print-only; no network, no
deletion, no secrets, and no writing outside stdout.
"""
import argparse


def run(a):
    rate=a.units_sold/a.units_received*100; weekly=a.units_sold/a.weeks
    return f"sell_through_percent: {rate:.1f}\nunits_remaining: {a.units_received-a.units_sold}\nweeks_to_clear_at_current_rate: {(a.units_received-a.units_sold)/weekly:.1f}"


def main():
    p = argparse.ArgumentParser(description='Sell-through rate and remaining stock weeks')
    p.add_argument("--units-received", type=int, default=1200, help='Units received')
    p.add_argument("--units-sold", type=int, default=870, help='Units sold')
    p.add_argument("--weeks", type=float, default=6, help='Weeks on sale')
    a = p.parse_args()
    print(run(a))


if __name__ == "__main__":
    main()
