#!/usr/bin/env python3
# housekeeping_staff_needed.py
# Source: original (written for this reference collection; not collected from an external project)
# Author: ai-agents-complete-reference contributors
# Licence: MIT
# Source URL: none (original work)
# Usage: python3 housekeeping_staff_needed.py --help
# Safety: local only; no network, no deletion, no external commands, no secrets;
#         print-only, writes nothing.
"""Housekeepers needed for departures and stayovers.

Usage: python3 housekeeping_staff_needed.py [--help] [options]
Runs with sensible demo defaults when called with no arguments.
Safety: offline, standard library only, print-only; no network, no
deletion, no secrets, and no writing outside stdout.
"""
import argparse


def run(a):
    minutes=a.departures*a.minutes_departure+a.stayovers*a.minutes_stayover
    import math
    return f"total_cleaning_hours: {minutes/60:.1f}\nhousekeepers_needed: {math.ceil(minutes/60/a.shift_hours)}"


def main():
    p = argparse.ArgumentParser(description='Housekeepers needed for departures and stayovers')
    p.add_argument("--departures", type=int, default=55, help='Departure rooms')
    p.add_argument("--stayovers", type=int, default=40, help='Stayover rooms')
    p.add_argument("--minutes-departure", type=float, default=32, help='Minutes per departure clean')
    p.add_argument("--minutes-stayover", type=float, default=18, help='Minutes per stayover')
    p.add_argument("--shift-hours", type=float, default=7.5, help='Productive shift hours')
    a = p.parse_args()
    print(run(a))


if __name__ == "__main__":
    main()
