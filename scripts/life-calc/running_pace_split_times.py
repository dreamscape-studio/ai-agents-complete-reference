#!/usr/bin/env python3
"""Running pace and per-kilometre splits for a target finish time

Usage: python3 running_pace_split_times.py [--help] [options]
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
    pace=a.target_minutes/a.distance_km; mins=int(pace); secs=round((pace-mins)*60)
    rows=[f"{k} km: {pace*k:.2f} min" for k in (1,5,int(a.distance_km)) if k<=a.distance_km]
    return f"pace: {mins}:{secs:02d} per km\nspeed km/h: {a.distance_km/(a.target_minutes/60):.2f}\n" + "\n".join(rows)


def main():
    p = argparse.ArgumentParser(description='Running pace and per-kilometre splits for a target finish time')
    p.add_argument("--distance-km", type=float, default=10.0, help='Distance km')
    p.add_argument("--target-minutes", type=float, default=52.0, help='Target finish minutes')
    a = p.parse_args()
    print(run(a))


if __name__ == "__main__":
    main()
