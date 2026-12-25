#!/usr/bin/env python3
"""Detergent doses per bottle and cost per wash

Usage: python3 laundry_detergent_doses.py [--help] [options]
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
    doses=a.bottle_ml/a.dose_ml
    return f"doses per bottle: {doses:.1f}\ncost per wash: {a.bottle_price/doses:.3f}\nweeks per bottle: {doses/a.washes_per_week:.2f}" 


def main():
    p = argparse.ArgumentParser(description='Detergent doses per bottle and cost per wash')
    p.add_argument("--bottle-ml", type=float, default=3000.0, help='Bottle size ml')
    p.add_argument("--dose-ml", type=float, default=55.0, help='Dose per wash ml')
    p.add_argument("--bottle-price", type=float, default=11.0, help='Bottle price')
    p.add_argument("--washes-per-week", type=int, default=5, help='Washes per week')
    a = p.parse_args()
    print(run(a))


if __name__ == "__main__":
    main()
