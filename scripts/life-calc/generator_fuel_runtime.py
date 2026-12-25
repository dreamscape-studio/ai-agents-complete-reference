#!/usr/bin/env python3
"""Generator runtime and fuel needed for an outage window

Usage: python3 generator_fuel_runtime.py [--help] [options]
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
    runtime=a.tank_litres/a.consumption_l_h; needed=a.consumption_l_h*a.outage_hours
    return f"runtime per tank: {runtime:.2f} h\nfuel for {a.outage_hours} h: {needed:.2f} L\nrefills needed: {max(0,math.ceil(needed/a.tank_litres)-1)}" 


def main():
    p = argparse.ArgumentParser(description='Generator runtime and fuel needed for an outage window')
    p.add_argument("--tank-litres", type=float, default=15.0, help='Tank size litres')
    p.add_argument("--consumption-l-h", type=float, default=1.4, help='Consumption litres per hour at load')
    p.add_argument("--outage-hours", type=float, default=18.0, help='Outage hours to cover')
    a = p.parse_args()
    print(run(a))


if __name__ == "__main__":
    main()
