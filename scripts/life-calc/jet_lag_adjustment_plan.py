#!/usr/bin/env python3
"""Jet-lag adjustment days from time zones crossed and direction

Usage: python3 jet_lag_adjustment_plan.py [--help] [options]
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
    rate=1.0 if a.direction.lower()=="east" else 1.5
    days=a.zones/rate
    return f"direction: {a.direction}\nestimated adjustment days: {days:.1f}\ntip: shift sleep by 1 h/day before departure" 


def main():
    p = argparse.ArgumentParser(description='Jet-lag adjustment days from time zones crossed and direction')
    p.add_argument("--zones", type=int, default=7, help='Time zones crossed')
    p.add_argument("--direction", type=str, default='east', help='east or west')
    a = p.parse_args()
    print(run(a))


if __name__ == "__main__":
    main()
