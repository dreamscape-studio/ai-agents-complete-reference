#!/usr/bin/env python3
"""Roasting time from meat weight with per-kg rate plus resting time

Usage: python3 meat_cooking_time_weight.py [--help] [options]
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
    cook=a.weight_kg*a.minutes_per_kg
    return f"cooking minutes: {cook:.0f} ({cook/60:.2f} h)\nplus rest: {a.rest_minutes} min\ntotal: {cook+a.rest_minutes:.0f} min" 


def main():
    p = argparse.ArgumentParser(description='Roasting time from meat weight with per-kg rate plus resting time')
    p.add_argument("--weight-kg", type=float, default=2.4, help='Joint weight kg')
    p.add_argument("--minutes-per-kg", type=float, default=35.0, help='Minutes per kg')
    p.add_argument("--rest-minutes", type=int, default=20, help='Resting minutes')
    a = p.parse_args()
    print(run(a))


if __name__ == "__main__":
    main()
