#!/usr/bin/env python3
# appliance_running_cost.py
# Source: original (written for this reference collection; not collected from an external project)
# Author: ai-agents-complete-reference contributors
# Licence: MIT
# Source URL: none (original work)
# Usage: python3 appliance_running_cost.py --help
# Safety: local only; no network, no deletion, no external commands, no secrets;
#         print-only, writes nothing.
"""Running cost of an appliance over a month and year.

Usage: python3 appliance_running_cost.py [--help] [options]
Runs with sensible demo defaults when called with no arguments.
Safety: offline, standard library only, print-only; no network, no
deletion, no secrets, and no writing outside stdout.
"""
import argparse


def run(a):
    kwh_day=a.watts/1000*a.hours_per_day
    return f"kwh_per_day: {kwh_day:.2f}\ncost_per_day: {kwh_day*a.price_per_kwh:.2f}\ncost_per_month: {kwh_day*30*a.price_per_kwh:.2f}\ncost_per_year: {kwh_day*365*a.price_per_kwh:.2f}"


def main():
    p = argparse.ArgumentParser(description='Running cost of an appliance over a month and year')
    p.add_argument("--watts", type=float, default=1500, help='Appliance watts')
    p.add_argument("--hours-per-day", type=float, default=2.5, help='Hours used per day')
    p.add_argument("--price-per-kwh", type=float, default=0.3, help='Price per kWh')
    a = p.parse_args()
    print(run(a))


if __name__ == "__main__":
    main()
