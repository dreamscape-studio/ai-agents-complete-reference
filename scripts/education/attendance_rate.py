#!/usr/bin/env python3
# attendance_rate.py
# Source: original (written for this reference collection; not collected from an external project)
# Author: ai-agents-complete-reference contributors
# Licence: MIT
# Source URL: none (original work)
# Usage: python3 attendance_rate.py --help
# Safety: local only; no network, no deletion, no external commands, no secrets;
#         print-only, writes nothing.
"""Attendance rate and classes that can still be missed.

Usage: python3 attendance_rate.py [--help] [options]
Runs with sensible demo defaults when called with no arguments.
Safety: offline, standard library only, print-only; no network, no
deletion, no secrets, and no writing outside stdout.
"""
import argparse


def run(a):
    rate=a.attended/a.held*100; total=a.held+a.remaining
    need=a.minimum_percent/100*total-a.attended
    return f"current_rate_percent: {rate:.1f}\nmust_attend_of_remaining: {max(0,need):.1f}\ncan_miss_more: {max(0,a.remaining-need):.1f}"


def main():
    p = argparse.ArgumentParser(description='Attendance rate and classes that can still be missed')
    p.add_argument("--attended", type=int, default=42, help='Classes attended')
    p.add_argument("--held", type=int, default=48, help='Classes held so far')
    p.add_argument("--remaining", type=int, default=12, help='Classes remaining')
    p.add_argument("--minimum-percent", type=float, default=80, help='Minimum required percent')
    a = p.parse_args()
    print(run(a))


if __name__ == "__main__":
    main()
