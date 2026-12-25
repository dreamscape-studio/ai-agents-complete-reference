#!/usr/bin/env python3
"""Years of phone photos that fit in a storage budget

Usage: python3 photo_storage_years_estimate.py [--help] [options]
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
    yearly=a.photos_per_day*365*a.photo_mb/1000+a.video_gb_month*12
    return f"yearly growth GB: {yearly:.2f}\nyears to fill: {a.storage_gb/yearly:.2f}" 


def main():
    p = argparse.ArgumentParser(description='Years of phone photos that fit in a storage budget')
    p.add_argument("--storage-gb", type=float, default=256.0, help='Storage GB')
    p.add_argument("--photo-mb", type=float, default=4.5, help='Average photo MB')
    p.add_argument("--photos-per-day", type=int, default=12, help='Photos per day')
    p.add_argument("--video-gb-month", type=float, default=3.0, help='Video GB per month')
    a = p.parse_args()
    print(run(a))


if __name__ == "__main__":
    main()
