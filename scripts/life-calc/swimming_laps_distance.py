#!/usr/bin/env python3
"""Pool laps for a target swim distance and estimated time

Usage: python3 swimming_laps_distance.py [--help] [options]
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
    laps=a.target_m/a.pool_m
    return f"lengths: {laps:.0f} ({laps/2:.1f} laps there-and-back)\nestimated minutes: {a.target_m/100*a.pace_min_100m:.1f}" 


def main():
    p = argparse.ArgumentParser(description='Pool laps for a target swim distance and estimated time')
    p.add_argument("--target-m", type=float, default=1500.0, help='Target distance m')
    p.add_argument("--pool-m", type=float, default=25.0, help='Pool length m')
    p.add_argument("--pace-min-100m", type=float, default=2.2, help='Pace minutes per 100 m')
    a = p.parse_args()
    print(run(a))


if __name__ == "__main__":
    main()
