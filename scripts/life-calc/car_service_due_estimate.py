#!/usr/bin/env python3
"""Estimate when the next car service is due by distance or time

Usage: python3 car_service_due_estimate.py [--help] [options]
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
    due_km=a.last_service_km+a.interval_km; left=due_km-a.current_km
    return f"due at: {due_km} km\nkm remaining: {left}\nmonths remaining approx: {left/a.km_per_month:.2f}" 


def main():
    p = argparse.ArgumentParser(description='Estimate when the next car service is due by distance or time')
    p.add_argument("--last-service-km", type=int, default=82000, help='Odometer at last service')
    p.add_argument("--current-km", type=int, default=89500, help='Current odometer')
    p.add_argument("--interval-km", type=int, default=10000, help='Service interval km')
    p.add_argument("--km-per-month", type=float, default=1100.0, help='Average km per month')
    a = p.parse_args()
    print(run(a))


if __name__ == "__main__":
    main()
