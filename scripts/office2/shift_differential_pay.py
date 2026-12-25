#!/usr/bin/env python3
"""Night-shift differential pay over a rota period

Usage: python3 shift_differential_pay.py [--help] [options]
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
    extra=a.hourly_rate*a.premium_percent/100*a.night_hours
    return f"premium per hour: {a.hourly_rate*a.premium_percent/100:.2f}\nextra pay: {extra:.2f}\nnight hours total: {a.hourly_rate*a.night_hours+extra:.2f}" 


def main():
    p = argparse.ArgumentParser(description='Night-shift differential pay over a rota period')
    p.add_argument("--hourly-rate", type=float, default=18.0, help='Base hourly rate')
    p.add_argument("--night-hours", type=float, default=32.0, help='Night hours')
    p.add_argument("--premium-percent", type=float, default=15.0, help='Premium percent')
    a = p.parse_args()
    print(run(a))


if __name__ == "__main__":
    main()
