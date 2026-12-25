#!/usr/bin/env python3
"""Meeting-room utilisation from booked versus available hours

Usage: python3 room_booking_utilisation.py [--help] [options]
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
    util=a.booked_hours/a.available_hours*100
    return f"utilisation: {util:.1f}%\nidle hours: {a.available_hours-a.booked_hours:.1f}\nbooked per room: {a.booked_hours/a.rooms:.1f} h" 


def main():
    p = argparse.ArgumentParser(description='Meeting-room utilisation from booked versus available hours')
    p.add_argument("--booked-hours", type=float, default=132.0, help='Booked hours in period')
    p.add_argument("--available-hours", type=float, default=200.0, help='Available hours in period')
    p.add_argument("--rooms", type=int, default=4, help='Rooms')
    a = p.parse_args()
    print(run(a))


if __name__ == "__main__":
    main()
