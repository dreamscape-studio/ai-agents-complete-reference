#!/usr/bin/env python3
"""Cash conversion cycle from inventory, receivable and payable days

Usage: python3 working_capital_cycle_days.py [--help] [options]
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
    cycle=a.inventory_days+a.receivable_days-a.payable_days
    return f"operating cycle: {a.inventory_days+a.receivable_days:.1f} days\ncash conversion cycle: {cycle:.1f} days" 


def main():
    p = argparse.ArgumentParser(description='Cash conversion cycle from inventory, receivable and payable days')
    p.add_argument("--inventory-days", type=float, default=45.0, help='Days inventory held')
    p.add_argument("--receivable-days", type=float, default=32.0, help='Days to collect payment')
    p.add_argument("--payable-days", type=float, default=28.0, help='Days taken to pay suppliers')
    a = p.parse_args()
    print(run(a))


if __name__ == "__main__":
    main()
