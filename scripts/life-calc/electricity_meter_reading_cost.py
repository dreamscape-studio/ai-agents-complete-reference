#!/usr/bin/env python3
"""Electricity cost between two meter readings with standing charge

Usage: python3 electricity_meter_reading_cost.py [--help] [options]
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
    used=a.end_kwh-a.start_kwh; energy=used*a.tariff; standing=a.standing_daily*a.days
    return f"used kWh: {used:.1f}\nenergy cost: {energy:.2f}\nstanding charge: {standing:.2f}\ntotal: {energy+standing:.2f}" 


def main():
    p = argparse.ArgumentParser(description='Electricity cost between two meter readings with standing charge')
    p.add_argument("--start-kwh", type=float, default=12450.0, help='Start reading kWh')
    p.add_argument("--end-kwh", type=float, default=12890.0, help='End reading kWh')
    p.add_argument("--tariff", type=float, default=0.28, help='Price per kWh')
    p.add_argument("--standing-daily", type=float, default=0.45, help='Standing charge per day')
    p.add_argument("--days", type=int, default=30, help='Billing days')
    a = p.parse_args()
    print(run(a))


if __name__ == "__main__":
    main()
