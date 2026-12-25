#!/usr/bin/env python3
"""Overtime pay with time-and-a-half and double-time tiers

Usage: python3 payroll_overtime_tiers.py [--help] [options]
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
    regular=min(a.hours,40); half=min(max(a.hours-40,0),8); double=max(a.hours-48,0)
    pay=a.hourly_rate*(regular+1.5*half+2*double)
    return f"regular h: {regular} at 1.5x: {half} at 2x: {double}\ngross pay: {pay:.2f}" 


def main():
    p = argparse.ArgumentParser(description='Overtime pay with time-and-a-half and double-time tiers')
    p.add_argument("--hourly-rate", type=float, default=20.0, help='Base hourly rate')
    p.add_argument("--hours", type=float, default=46.0, help='Hours worked in week')
    a = p.parse_args()
    print(run(a))


if __name__ == "__main__":
    main()
