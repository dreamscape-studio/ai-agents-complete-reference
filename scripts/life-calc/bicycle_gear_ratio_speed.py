#!/usr/bin/env python3
"""Bicycle speed from gear ratio, cadence and wheel size

Usage: python3 bicycle_gear_ratio_speed.py [--help] [options]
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
    ratio=a.chainring/a.cog; development=ratio*math.pi*a.wheel_diameter_m
    speed=development*a.cadence_rpm*60/1000
    return f"gear ratio: {ratio:.3f}\nmetres per pedal turn: {development:.3f}\nspeed km/h: {speed:.2f}" 


def main():
    p = argparse.ArgumentParser(description='Bicycle speed from gear ratio, cadence and wheel size')
    p.add_argument("--chainring", type=int, default=44, help='Chainring teeth')
    p.add_argument("--cog", type=int, default=16, help='Rear cog teeth')
    p.add_argument("--cadence-rpm", type=float, default=85.0, help='Pedalling cadence rpm')
    p.add_argument("--wheel-diameter-m", type=float, default=0.7, help='Wheel diameter m')
    a = p.parse_args()
    print(run(a))


if __name__ == "__main__":
    main()
