#!/usr/bin/env python3
"""Little's Law: lead time from work in progress and throughput

Usage: python3 kanban_wip_littles_law.py [--help] [options]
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
    lead=a.wip/a.throughput_per_day
    return f"average lead time days: {lead:.2f}\nWIP for a 4-day lead time: {4*a.throughput_per_day:.1f} items" 


def main():
    p = argparse.ArgumentParser(description="Little's Law: lead time from work in progress and throughput")
    p.add_argument("--wip", type=float, default=18.0, help='Items in progress')
    p.add_argument("--throughput-per-day", type=float, default=3.0, help='Items finished per day')
    a = p.parse_args()
    print(run(a))


if __name__ == "__main__":
    main()
