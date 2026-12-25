#!/usr/bin/env python3
"""Water litres for garden beds at a target watering depth

Usage: python3 garden_watering_litres_beds.py [--help] [options]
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
    litres=a.bed_area_m2*a.depth_mm
    return f"litres per watering: {litres:.1f}\nlitres per week: {litres*a.times_per_week:.1f}" 


def main():
    p = argparse.ArgumentParser(description='Water litres for garden beds at a target watering depth')
    p.add_argument("--bed-area-m2", type=float, default=18.0, help='Total bed area m2')
    p.add_argument("--depth-mm", type=float, default=12.0, help='Watering depth mm')
    p.add_argument("--times-per-week", type=int, default=3, help='Waterings per week')
    a = p.parse_args()
    print(run(a))


if __name__ == "__main__":
    main()
