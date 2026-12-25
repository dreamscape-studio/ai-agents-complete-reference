#!/usr/bin/env python3
# road_trip_fuel_split.py
# Source: original (written for this reference collection; not collected from an external project)
# Author: ai-agents-complete-reference contributors
# Licence: MIT
# Source URL: none (original work)
# Usage: python3 road_trip_fuel_split.py --help
# Safety: local only; no network, no deletion, no external commands, no secrets;
#         print-only, writes nothing.
"""Road-trip fuel cost split between passengers.

Usage: python3 road_trip_fuel_split.py [--help] [options]
Runs with sensible demo defaults when called with no arguments.
Safety: offline, standard library only, print-only; no network, no
deletion, no secrets, and no writing outside stdout.
"""
import argparse


def run(a):
    cost=a.distance_km*a.litres_per_100km/100*a.price_per_litre
    return f"total_fuel_cost: {cost:.2f}\nper_person: {cost/a.people:.2f}"


def main():
    p = argparse.ArgumentParser(description='Road-trip fuel cost split between passengers')
    p.add_argument("--distance-km", type=float, default=900, help='Distance km')
    p.add_argument("--litres-per-100km", type=float, default=7.5, help='Consumption per 100 km')
    p.add_argument("--price-per-litre", type=float, default=1.7, help='Fuel price per litre')
    p.add_argument("--people", type=int, default=4, help='People sharing')
    a = p.parse_args()
    print(run(a))


if __name__ == "__main__":
    main()
