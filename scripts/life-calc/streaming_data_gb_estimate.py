#!/usr/bin/env python3
"""Data used streaming video at a bitrate for a number of hours

Usage: python3 streaming_data_gb_estimate.py [--help] [options]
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
    gb=a.bitrate_mbps*3600*a.hours/8/1000
    return f"data used: {gb:.2f} GB\nper hour: {gb/a.hours:.3f} GB" 


def main():
    p = argparse.ArgumentParser(description='Data used streaming video at a bitrate for a number of hours')
    p.add_argument("--bitrate-mbps", type=float, default=5.0, help='Stream bitrate Mbps')
    p.add_argument("--hours", type=float, default=26.0, help='Hours watched')
    a = p.parse_args()
    print(run(a))


if __name__ == "__main__":
    main()
