#!/usr/bin/env python3
"""Compare monthly commute cost and time for car versus transit pass

Usage: python3 commute_cost_compare_modes.py [--help] [options]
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
    car=a.car_daily_cost*a.workdays
    return (f"car monthly: {car:.2f}, time {a.car_minutes*2*a.workdays/60:.1f} h\n"
            f"transit monthly: {a.transit_monthly:.2f}, time {a.transit_minutes*2*a.workdays/60:.1f} h\n"
            f"cheaper: {'car' if car<a.transit_monthly else 'transit'} by {abs(car-a.transit_monthly):.2f}")


def main():
    p = argparse.ArgumentParser(description='Compare monthly commute cost and time for car versus transit pass')
    p.add_argument("--car-daily-cost", type=float, default=9.0, help='Car cost per day all-in')
    p.add_argument("--transit-monthly", type=float, default=65.0, help='Transit pass monthly')
    p.add_argument("--workdays", type=int, default=21, help='Workdays per month')
    p.add_argument("--car-minutes", type=int, default=35, help='Car minutes each way')
    p.add_argument("--transit-minutes", type=int, default=50, help='Transit minutes each way')
    a = p.parse_args()
    print(run(a))


if __name__ == "__main__":
    main()
