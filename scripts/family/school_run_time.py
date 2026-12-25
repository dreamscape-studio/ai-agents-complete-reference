#!/usr/bin/env python3
# school_run_time.py
# Source: original (written for this reference collection; not collected from an external project)
# Author: ai-agents-complete-reference contributors
# Licence: MIT
# Source URL: none (original work)
# Usage: python3 school_run_time.py --help
# Safety: local only; no network, no deletion, no external commands, no secrets;
#         print-only, writes nothing.
"""Weekly time spent on the school run.

Usage: python3 school_run_time.py [--help] [options]
Runs with sensible demo defaults when called with no arguments.
Safety: offline, standard library only, print-only; no network, no
deletion, no secrets, and no writing outside stdout.
"""
import argparse


def run(a):
    daily=a.one_way_minutes*2*a.trips_per_day
    return f"minutes_per_day: {daily:.0f}\nhours_per_week: {daily*a.days_per_week/60:.1f}\nhours_per_school_year_38w: {daily*a.days_per_week*38/60:.0f}"


def main():
    p = argparse.ArgumentParser(description='Weekly time spent on the school run')
    p.add_argument("--one-way-minutes", type=float, default=18, help='One-way minutes')
    p.add_argument("--trips-per-day", type=int, default=2, help='Round trips per day')
    p.add_argument("--days-per-week", type=int, default=5, help='School days per week')
    a = p.parse_args()
    print(run(a))


if __name__ == "__main__":
    main()
