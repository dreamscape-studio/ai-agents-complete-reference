#!/usr/bin/env python3
"""Energy and cost to boil a kettle, and waste from overfilling

Usage: python3 kettle_boil_energy_cost.py [--help] [options]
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
    def kwh(litres): return litres*4.186*80/3600
    full,need=kwh(a.water_litres),kwh(a.needed_litres)
    return f"boiling {a.water_litres} L: {full:.4f} kWh cost {full*a.tariff:.4f}\nneeded only: {need:.4f} kWh\nwaste per boil: {(full-need)*a.tariff:.4f}" 


def main():
    p = argparse.ArgumentParser(description='Energy and cost to boil a kettle, and waste from overfilling')
    p.add_argument("--water-litres", type=float, default=1.0, help='Water boiled litres')
    p.add_argument("--needed-litres", type=float, default=0.35, help='Water actually needed litres')
    p.add_argument("--tariff", type=float, default=0.28, help='Price per kWh')
    a = p.parse_args()
    print(run(a))


if __name__ == "__main__":
    main()
