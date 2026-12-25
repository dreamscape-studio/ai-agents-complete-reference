#!/usr/bin/env python3
"""Taxi fare from flag fall, distance rate, waiting time and tip

Usage: python3 taxi_fare_estimate.py [--help] [options]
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
    fare=a.flag_fall+a.distance_km*a.per_km+a.waiting_min*a.per_min_wait
    return f"fare before tip: {fare:.2f}\ntip: {fare*a.tip_percent/100:.2f}\ntotal: {fare*(1+a.tip_percent/100):.2f}" 


def main():
    p = argparse.ArgumentParser(description='Taxi fare from flag fall, distance rate, waiting time and tip')
    p.add_argument("--flag-fall", type=float, default=3.5, help='Flag-fall charge')
    p.add_argument("--distance-km", type=float, default=12.0, help='Distance km')
    p.add_argument("--per-km", type=float, default=1.8, help='Rate per km')
    p.add_argument("--waiting-min", type=float, default=6.0, help='Waiting minutes')
    p.add_argument("--per-min-wait", type=float, default=0.4, help='Waiting rate per minute')
    p.add_argument("--tip-percent", type=float, default=10.0, help='Tip percent')
    a = p.parse_args()
    print(run(a))


if __name__ == "__main__":
    main()
