#!/usr/bin/env python3
# appliance_replacement_payback.py
# Source: original (written for this reference collection; not collected from an external project)
# Author: ai-agents-complete-reference contributors
# Licence: MIT
# Source URL: none (original work)
# Usage: python3 appliance_replacement_payback.py --help
# Safety: local only; no network, no deletion, no external commands, no secrets;
#         print-only, writes nothing.
"""Payback period for a more efficient appliance.

Usage: python3 appliance_replacement_payback.py [--help] [options]
Runs with sensible demo defaults when called with no arguments.
Safety: offline, standard library only, print-only; no network, no
deletion, no secrets, and no writing outside stdout.
"""
import argparse


def run(a):
    saving=(a.old_kwh_year-a.new_kwh_year)*a.price_per_kwh
    return f"annual_saving: {saving:.2f}\npayback_years: {a.price_difference/saving:.1f}\nsaving_over_10_years: {saving*10-a.price_difference:.2f}"


def main():
    p = argparse.ArgumentParser(description='Payback period for a more efficient appliance')
    p.add_argument("--price-difference", type=float, default=220, help='Extra price of efficient model')
    p.add_argument("--old-kwh-year", type=float, default=520, help='Old model kWh per year')
    p.add_argument("--new-kwh-year", type=float, default=310, help='New model kWh per year')
    p.add_argument("--price-per-kwh", type=float, default=0.3, help='Price per kWh')
    a = p.parse_args()
    print(run(a))


if __name__ == "__main__":
    main()
