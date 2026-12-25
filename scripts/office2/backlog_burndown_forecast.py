#!/usr/bin/env python3
"""Forecast backlog completion from recent weekly throughput

Usage: python3 backlog_burndown_forecast.py [--help] [options]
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
    done=[float(x) for x in a.weekly_done.split(",")]; rate=statistics.mean(done)
    return f"average throughput/week: {rate:.2f}\nweeks to clear: {a.backlog_items/rate:.2f}\nrange at min/max pace: {a.backlog_items/max(done):.1f}-{a.backlog_items/min(done):.1f} weeks" 


def main():
    p = argparse.ArgumentParser(description='Forecast backlog completion from recent weekly throughput')
    p.add_argument("--backlog-items", type=int, default=140, help='Items remaining')
    p.add_argument("--weekly-done", type=str, default='12,15,11,14', help='Items finished per recent week')
    a = p.parse_args()
    print(run(a))


if __name__ == "__main__":
    main()
