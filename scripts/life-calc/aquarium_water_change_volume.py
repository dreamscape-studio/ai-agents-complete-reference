#!/usr/bin/env python3
"""Aquarium partial water change volume and conditioner dose

Usage: python3 aquarium_water_change_volume.py [--help] [options]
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
    changed=a.tank_litres*a.change_percent/100
    return f"water to change: {changed:.1f} L\nconditioner dose: {changed/10*a.conditioner_ml_per_10l:.2f} ml" 


def main():
    p = argparse.ArgumentParser(description='Aquarium partial water change volume and conditioner dose')
    p.add_argument("--tank-litres", type=float, default=120.0, help='Tank volume litres')
    p.add_argument("--change-percent", type=float, default=25.0, help='Change percent')
    p.add_argument("--conditioner-ml-per-10l", type=float, default=1.0, help='Conditioner ml per 10 litres changed')
    a = p.parse_args()
    print(run(a))


if __name__ == "__main__":
    main()
