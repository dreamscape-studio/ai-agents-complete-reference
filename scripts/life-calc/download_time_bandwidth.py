#!/usr/bin/env python3
"""Download time for a file at a given connection speed

Usage: python3 download_time_bandwidth.py [--help] [options]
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
    seconds=a.file_gb*8000/(a.speed_mbps*a.efficiency_percent/100)
    return f"seconds: {seconds:.1f}\nminutes: {seconds/60:.2f}" 


def main():
    p = argparse.ArgumentParser(description='Download time for a file at a given connection speed')
    p.add_argument("--file-gb", type=float, default=4.7, help='File size GB')
    p.add_argument("--speed-mbps", type=float, default=50.0, help='Connection speed Mbps')
    p.add_argument("--efficiency-percent", type=float, default=90.0, help='Real-world efficiency percent')
    a = p.parse_args()
    print(run(a))


if __name__ == "__main__":
    main()
