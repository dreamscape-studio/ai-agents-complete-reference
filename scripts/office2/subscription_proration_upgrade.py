#!/usr/bin/env python3
"""Prorated charge when upgrading a subscription mid-cycle

Usage: python3 subscription_proration_upgrade.py [--help] [options]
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
    remaining=a.cycle_days-a.days_used
    credit=a.old_monthly*remaining/a.cycle_days; charge=a.new_monthly*remaining/a.cycle_days
    return f"unused credit: {credit:.2f}\nnew plan remainder: {charge:.2f}\ndue now: {charge-credit:.2f}" 


def main():
    p = argparse.ArgumentParser(description='Prorated charge when upgrading a subscription mid-cycle')
    p.add_argument("--old-monthly", type=float, default=20.0, help='Old plan monthly price')
    p.add_argument("--new-monthly", type=float, default=35.0, help='New plan monthly price')
    p.add_argument("--days-used", type=int, default=12, help='Days used in cycle')
    p.add_argument("--cycle-days", type=int, default=30, help='Cycle length days')
    a = p.parse_args()
    print(run(a))


if __name__ == "__main__":
    main()
