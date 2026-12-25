#!/usr/bin/env python3
"""Wake-up times aligned to 90-minute sleep cycles from bedtime

Usage: python3 sleep_cycle_wake_times.py [--help] [options]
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
    start=datetime.strptime(a.bedtime,"%H:%M")+timedelta(minutes=a.fall_asleep_min)
    rows=[]
    for cycles in range(3,7):
        wake=start+timedelta(minutes=90*cycles)
        rows.append(f"{cycles} cycles ({cycles*1.5:.1f} h): wake {wake.strftime('%H:%M')}")
    return "\n".join(rows)


def main():
    p = argparse.ArgumentParser(description='Wake-up times aligned to 90-minute sleep cycles from bedtime')
    p.add_argument("--bedtime", type=str, default='23:15', help='Bedtime HH:MM')
    p.add_argument("--fall-asleep-min", type=int, default=15, help='Minutes to fall asleep')
    a = p.parse_args()
    print(run(a))


if __name__ == "__main__":
    main()
