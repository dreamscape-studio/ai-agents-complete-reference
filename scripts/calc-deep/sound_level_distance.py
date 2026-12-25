#!/usr/bin/env python3
"""Sound pressure level change with distance from a reference point

Usage: python3 sound_level_distance.py [--help] [options]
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
    new=a.level_db-20*math.log10(a.distance_m/a.ref_m)
    return f"level at {a.distance_m:g} m: {new:.2f} dB\nchange: {new-a.level_db:.2f} dB\nintensity ratio: {10**((new-a.level_db)/10):.6f}" 


def main():
    p = argparse.ArgumentParser(description='Sound pressure level change with distance from a reference point')
    p.add_argument("--level-db", type=float, default=90.0, help='Level at reference distance dB')
    p.add_argument("--ref-m", type=float, default=1.0, help='Reference distance m')
    p.add_argument("--distance-m", type=float, default=16.0, help='New distance m')
    a = p.parse_args()
    print(run(a))


if __name__ == "__main__":
    main()
