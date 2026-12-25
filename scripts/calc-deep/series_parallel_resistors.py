#!/usr/bin/env python3
"""Equivalent resistance and power for series and parallel resistor sets

Usage: python3 series_parallel_resistors.py [--help] [options]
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
    r=[float(x) for x in a.resistors.split(",")]
    series=sum(r); parallel=1/sum(1/x for x in r)
    return f"series ohms: {series:.4f} current A: {a.voltage/series:.4f} power W: {a.voltage**2/series:.4f}\nparallel ohms: {parallel:.4f} current A: {a.voltage/parallel:.4f} power W: {a.voltage**2/parallel:.4f}" 


def main():
    p = argparse.ArgumentParser(description='Equivalent resistance and power for series and parallel resistor sets')
    p.add_argument("--resistors", type=str, default='10,20,30', help='Resistances in ohms')
    p.add_argument("--voltage", type=float, default=12.0, help='Supply voltage')
    a = p.parse_args()
    print(run(a))


if __name__ == "__main__":
    main()
