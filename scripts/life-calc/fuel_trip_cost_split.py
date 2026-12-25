#!/usr/bin/env python3
"""Road-trip fuel cost split between passengers

Usage: python3 fuel_trip_cost_split.py [--help] [options]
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
    litres=a.distance_km*a.consumption_l_100km/100; cost=litres*a.fuel_price
    return f"fuel litres: {litres:.2f}\ntotal cost: {cost:.2f}\nper person: {cost/a.people:.2f}" 


def main():
    p = argparse.ArgumentParser(description='Road-trip fuel cost split between passengers')
    p.add_argument("--distance-km", type=float, default=640.0, help='Trip distance km')
    p.add_argument("--consumption-l-100km", type=float, default=7.2, help='Fuel use litres per 100 km')
    p.add_argument("--fuel-price", type=float, default=1.65, help='Price per litre')
    p.add_argument("--people", type=int, default=4, help='People sharing')
    a = p.parse_args()
    print(run(a))


if __name__ == "__main__":
    main()
