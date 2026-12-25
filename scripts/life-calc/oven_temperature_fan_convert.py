#!/usr/bin/env python3
"""Convert oven temperatures between conventional, fan and gas mark

Usage: python3 oven_temperature_fan_convert.py [--help] [options]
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
    fan=a.celsius-20; fahrenheit=a.celsius*9/5+32
    gas=max(1,round((a.celsius-121)/14)) if a.celsius>=121 else 1
    return f"conventional: {a.celsius:.0f} C / {fahrenheit:.0f} F\nfan oven: {fan:.0f} C\ngas mark approx: {gas}" 


def main():
    p = argparse.ArgumentParser(description='Convert oven temperatures between conventional, fan and gas mark')
    p.add_argument("--celsius", type=float, default=200.0, help='Conventional oven Celsius')
    a = p.parse_args()
    print(run(a))


if __name__ == "__main__":
    main()
