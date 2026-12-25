#!/usr/bin/env python3
"""Fuel stops needed on a long drive from tank range

Usage: python3 road_trip_fuel_stops.py [--help] [options]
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
    usable=a.tank_litres*(1-a.reserve_percent/100)
    range_km=usable/a.consumption_l_100km*100
    legs=math.ceil(a.distance_km/range_km)
    return f"usable range km: {range_km:.0f}\nlegs: {legs}\nfuel stops en route: {legs-1}" 


def main():
    p = argparse.ArgumentParser(description='Fuel stops needed on a long drive from tank range')
    p.add_argument("--distance-km", type=float, default=1450.0, help='Distance km')
    p.add_argument("--tank-litres", type=float, default=45.0, help='Tank litres')
    p.add_argument("--consumption-l-100km", type=float, default=6.8, help='Consumption per 100 km')
    p.add_argument("--reserve-percent", type=float, default=15.0, help='Reserve kept in tank percent')
    a = p.parse_args()
    print(run(a))


if __name__ == "__main__":
    main()
