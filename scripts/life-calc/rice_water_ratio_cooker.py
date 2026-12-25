#!/usr/bin/env python3
"""Rice and water amounts by ratio for a number of servings

Usage: python3 rice_water_ratio_cooker.py [--help] [options]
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
    rice=a.servings*a.rice_g_each; cups=rice/185; water_ml=cups*a.water_ratio*240
    return f"dry rice: {rice:.0f} g ({cups:.2f} cups)\nwater: {water_ml:.0f} ml" 


def main():
    p = argparse.ArgumentParser(description='Rice and water amounts by ratio for a number of servings')
    p.add_argument("--servings", type=int, default=4, help='Servings')
    p.add_argument("--rice-g-each", type=float, default=75.0, help='Dry rice grams per serving')
    p.add_argument("--water-ratio", type=float, default=1.5, help='Water to rice ratio by volume')
    a = p.parse_args()
    print(run(a))


if __name__ == "__main__":
    main()
