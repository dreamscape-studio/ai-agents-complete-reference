#!/usr/bin/env python3
"""Allowed downtime budget for an uptime SLA percentage

Usage: python3 sla_uptime_downtime_budget.py [--help] [options]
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
    down=1-a.uptime_percent/100
    return (f"per day: {down*24*60:.2f} minutes\nper 30-day month: {down*30*24*60:.2f} minutes\n"
            f"per year: {down*365*24:.2f} hours")


def main():
    p = argparse.ArgumentParser(description='Allowed downtime budget for an uptime SLA percentage')
    p.add_argument("--uptime-percent", type=float, default=99.9, help='SLA uptime percent')
    a = p.parse_args()
    print(run(a))


if __name__ == "__main__":
    main()
