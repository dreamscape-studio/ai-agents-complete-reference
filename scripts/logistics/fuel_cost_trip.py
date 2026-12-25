#!/usr/bin/env python3
# fuel_cost_trip.py
# Source: original (written for this reference collection; not collected from an external project)
# Author: ai-agents-complete-reference contributors
# Licence: MIT
# Source URL: none (original work)
# Usage: python3 fuel_cost_trip.py --help
# Safety: local only; no network, no deletion, no external commands, no secrets;
#         print-only, writes nothing.
"""Trip fuel cost and cost per kilometre.

Usage: python3 fuel_cost_trip.py [--help] [options]
Runs with sensible demo defaults when called with no arguments.
Safety: offline, standard library only, print-only; no network, no
deletion, no secrets, and no writing outside stdout.
"""
import argparse


def run(a):
    litres=a.distance_km*a.litres_per_100km/100; cost=litres*a.price_per_litre
    return f"fuel_litres: {litres:.1f}\nfuel_cost: {cost:.2f}\ncost_per_km: {cost/a.distance_km:.3f}"


def main():
    p = argparse.ArgumentParser(description='Trip fuel cost and cost per kilometre')
    p.add_argument("--distance-km", type=float, default=620, help='Distance km')
    p.add_argument("--litres-per-100km", type=float, default=9.5, help='Consumption litres per 100 km')
    p.add_argument("--price-per-litre", type=float, default=1.6, help='Fuel price per litre')
    a = p.parse_args()
    print(run(a))


if __name__ == "__main__":
    main()
