#!/usr/bin/env python3
"""Safety stock from demand variability and a service-level z factor

Usage: python3 safety_stock_service_level.py [--help] [options]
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
    ss=a.z*a.daily_sd*math.sqrt(a.lead_days)
    return f"safety stock: {ss:.2f} units\nlead-time demand sd: {a.daily_sd*math.sqrt(a.lead_days):.2f}" 


def main():
    p = argparse.ArgumentParser(description='Safety stock from demand variability and a service-level z factor')
    p.add_argument("--daily-sd", type=float, default=8.0, help='Std dev of daily demand')
    p.add_argument("--lead-days", type=float, default=9.0, help='Lead time days')
    p.add_argument("--z", type=float, default=1.65, help='z for service level (1.65 ~ 95%)')
    a = p.parse_args()
    print(run(a))


if __name__ == "__main__":
    main()
