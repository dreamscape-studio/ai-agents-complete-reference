#!/usr/bin/env python3
"""Remaining amount after exponential decay and time to a target fraction

Usage: python3 exponential_decay_half_life.py [--help] [options]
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
    rem=a.initial*0.5**(a.elapsed/a.half_life)
    t10=a.half_life*math.log(0.1)/math.log(0.5)
    return f"remaining: {rem:.4f} ({rem/a.initial*100:.2f}%)\ntime to 10%: {t10:.4f}" 


def main():
    p = argparse.ArgumentParser(description='Remaining amount after exponential decay and time to a target fraction')
    p.add_argument("--initial", type=float, default=100.0, help='Initial amount')
    p.add_argument("--half-life", type=float, default=5.0, help='Half-life (same time unit)')
    p.add_argument("--elapsed", type=float, default=12.0, help='Elapsed time')
    a = p.parse_args()
    print(run(a))


if __name__ == "__main__":
    main()
