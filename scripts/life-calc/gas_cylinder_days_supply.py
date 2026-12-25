#!/usr/bin/env python3
"""How long a gas cylinder lasts for daily cooking use

Usage: python3 gas_cylinder_days_supply.py [--help] [options]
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
    energy_kwh=a.cylinder_kg*12.8; daily=a.burner_kw*a.hours_per_day
    return f"energy in cylinder approx: {energy_kwh:.1f} kWh\ndaily use: {daily:.2f} kWh\ndays of supply: {energy_kwh/daily:.1f}" 


def main():
    p = argparse.ArgumentParser(description='How long a gas cylinder lasts for daily cooking use')
    p.add_argument("--cylinder-kg", type=float, default=12.5, help='Cylinder gas kg')
    p.add_argument("--burner-kw", type=float, default=2.0, help='Burner power kW')
    p.add_argument("--hours-per-day", type=float, default=1.5, help='Cooking hours per day')
    a = p.parse_args()
    print(run(a))


if __name__ == "__main__":
    main()
