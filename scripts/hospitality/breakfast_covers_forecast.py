#!/usr/bin/env python3
# breakfast_covers_forecast.py
# Source: original (written for this reference collection; not collected from an external project)
# Author: ai-agents-complete-reference contributors
# Licence: MIT
# Source URL: none (original work)
# Usage: python3 breakfast_covers_forecast.py --help
# Safety: local only; no network, no deletion, no external commands, no secrets;
#         print-only, writes nothing.
"""Breakfast covers forecast from in-house guests.

Usage: python3 breakfast_covers_forecast.py [--help] [options]
Runs with sensible demo defaults when called with no arguments.
Safety: offline, standard library only, print-only; no network, no
deletion, no secrets, and no writing outside stdout.
"""
import argparse


def run(a):
    covers=a.guests_in_house*a.take_rate_percent/100
    return f"forecast_covers: {covers:.0f}\nfood_cost_estimate: {covers*a.cost_per_cover:.2f}"


def main():
    p = argparse.ArgumentParser(description='Breakfast covers forecast from in-house guests')
    p.add_argument("--guests-in-house", type=int, default=180, help='Guests in house')
    p.add_argument("--take-rate-percent", type=float, default=68, help='Percent taking breakfast')
    p.add_argument("--cost-per-cover", type=float, default=6.5, help='Food cost per cover')
    a = p.parse_args()
    print(run(a))


if __name__ == "__main__":
    main()
