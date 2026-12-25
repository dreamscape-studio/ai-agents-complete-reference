#!/usr/bin/env python3
"""Charging time for a battery from charger power and efficiency

Usage: python3 battery_charge_time_estimate.py [--help] [options]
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
    needed=a.capacity_wh*(1-a.charge_percent/100)
    hours=needed/(a.charger_w*a.efficiency_percent/100)
    return f"energy to add: {needed:.1f} Wh\ncharge time hours: {hours:.2f} ({hours*60:.0f} min)" 


def main():
    p = argparse.ArgumentParser(description='Charging time for a battery from charger power and efficiency')
    p.add_argument("--capacity-wh", type=float, default=500.0, help='Battery capacity Wh')
    p.add_argument("--charge-percent", type=float, default=20.0, help='Current charge percent')
    p.add_argument("--charger-w", type=float, default=65.0, help='Charger power W')
    p.add_argument("--efficiency-percent", type=float, default=85.0, help='Charging efficiency percent')
    a = p.parse_args()
    print(run(a))


if __name__ == "__main__":
    main()
