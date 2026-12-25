#!/usr/bin/env python3
# room_nights_revenue.py
# Source: original (written for this reference collection; not collected from an external project)
# Author: ai-agents-complete-reference contributors
# Licence: MIT
# Source URL: none (original work)
# Usage: python3 room_nights_revenue.py --help
# Safety: local only; no network, no deletion, no external commands, no secrets;
#         print-only, writes nothing.
"""Room-night revenue over a season at an occupancy rate.

Usage: python3 room_nights_revenue.py [--help] [options]
Runs with sensible demo defaults when called with no arguments.
Safety: offline, standard library only, print-only; no network, no
deletion, no secrets, and no writing outside stdout.
"""
import argparse


def run(a):
    sold=a.rooms*a.nights*a.occupancy_percent/100
    return f"room_nights_sold: {sold:.0f}\nrevenue: {sold*a.adr:.2f}"


def main():
    p = argparse.ArgumentParser(description='Room-night revenue over a season at an occupancy rate')
    p.add_argument("--rooms", type=int, default=80, help='Rooms')
    p.add_argument("--nights", type=int, default=90, help='Nights in season')
    p.add_argument("--occupancy-percent", type=float, default=72, help='Occupancy percent')
    p.add_argument("--adr", type=float, default=135, help='Average daily rate')
    a = p.parse_args()
    print(run(a))


if __name__ == "__main__":
    main()
