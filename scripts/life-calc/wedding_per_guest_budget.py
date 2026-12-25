#!/usr/bin/env python3
"""Wedding budget split per guest across venue, food and extras

Usage: python3 wedding_per_guest_budget.py [--help] [options]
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
    food=a.food_per_guest*a.guests; total=a.venue+food+a.extras
    return f"food total: {food:.2f}\ngrand total: {total:.2f}\nper guest: {total/a.guests:.2f}" 


def main():
    p = argparse.ArgumentParser(description='Wedding budget split per guest across venue, food and extras')
    p.add_argument("--guests", type=int, default=140, help='Guest count')
    p.add_argument("--venue", type=float, default=6000.0, help='Venue cost')
    p.add_argument("--food-per-guest", type=float, default=55.0, help='Food per guest')
    p.add_argument("--extras", type=float, default=3500.0, help='Other costs')
    a = p.parse_args()
    print(run(a))


if __name__ == "__main__":
    main()
