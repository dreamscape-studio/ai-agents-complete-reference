#!/usr/bin/env python3
# banquet_seating_capacity.py
# Source: original (written for this reference collection; not collected from an external project)
# Author: ai-agents-complete-reference contributors
# Licence: MIT
# Source URL: none (original work)
# Usage: python3 banquet_seating_capacity.py --help
# Safety: local only; no network, no deletion, no external commands, no secrets;
#         print-only, writes nothing.
"""Banquet capacity by seating style area per guest.

Usage: python3 banquet_seating_capacity.py [--help] [options]
Runs with sensible demo defaults when called with no arguments.
Safety: offline, standard library only, print-only; no network, no
deletion, no secrets, and no writing outside stdout.
"""
import argparse


def run(a):
    import math
    return f"guest_capacity: {math.floor(a.hall_m2/a.m2_per_guest)}\nrounds_of_10: {math.floor(a.hall_m2/a.m2_per_guest/10)}"


def main():
    p = argparse.ArgumentParser(description='Banquet capacity by seating style area per guest')
    p.add_argument("--hall-m2", type=float, default=320, help='Hall area m2')
    p.add_argument("--m2-per-guest", type=float, default=1.4, help='Square metres per guest')
    a = p.parse_args()
    print(run(a))


if __name__ == "__main__":
    main()
