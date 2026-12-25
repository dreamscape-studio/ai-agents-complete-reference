#!/usr/bin/env python3
"""Days a bag of pet food lasts at a daily ration

Usage: python3 pet_food_days_supply.py [--help] [options]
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
    days=a.bag_kg*1000/a.daily_g
    return f"days of supply: {days:.1f}\ncost per day: {a.price/days:.3f}\nbags per year: {365/days:.2f}" 


def main():
    p = argparse.ArgumentParser(description='Days a bag of pet food lasts at a daily ration')
    p.add_argument("--bag-kg", type=float, default=12.0, help='Bag weight kg')
    p.add_argument("--daily-g", type=float, default=320.0, help='Daily ration grams')
    p.add_argument("--price", type=float, default=54.0, help='Bag price')
    a = p.parse_args()
    print(run(a))


if __name__ == "__main__":
    main()
