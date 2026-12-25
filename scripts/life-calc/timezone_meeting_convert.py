#!/usr/bin/env python3
"""Convert a meeting time between two UTC offsets

Usage: python3 timezone_meeting_convert.py [--help] [options]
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
    from datetime import datetime
    base=datetime.strptime(a.time,"%H:%M")
    shift=timedelta(hours=a.to_offset-a.from_offset); converted=base+shift
    day="same day" if converted.date()==base.date() else ("next day" if converted>base else "previous day")
    return f"{a.time} at UTC{a.from_offset:+g} = {converted.strftime('%H:%M')} at UTC{a.to_offset:+g} ({day})" 


def main():
    p = argparse.ArgumentParser(description='Convert a meeting time between two UTC offsets')
    p.add_argument("--time", type=str, default='15:00', help='Local time HH:MM')
    p.add_argument("--from-offset", type=float, default=2.0, help='Source UTC offset hours')
    p.add_argument("--to-offset", type=float, default=-5.0, help='Target UTC offset hours')
    a = p.parse_args()
    print(run(a))


if __name__ == "__main__":
    main()
