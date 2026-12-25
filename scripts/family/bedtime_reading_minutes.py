#!/usr/bin/env python3
# bedtime_reading_minutes.py
# Source: original (written for this reference collection; not collected from an external project)
# Author: ai-agents-complete-reference contributors
# Licence: MIT
# Source URL: none (original work)
# Usage: python3 bedtime_reading_minutes.py --help
# Safety: local only; no network, no deletion, no external commands, no secrets;
#         print-only, writes nothing.
"""Bedtime reading time to finish a chapter book.

Usage: python3 bedtime_reading_minutes.py [--help] [options]
Runs with sensible demo defaults when called with no arguments.
Safety: offline, standard library only, print-only; no network, no
deletion, no secrets, and no writing outside stdout.
"""
import argparse


def run(a):
    import math
    nights=math.ceil(a.pages/a.pages_per_night)
    return f"nights_to_finish: {nights}\nminutes_per_night: {a.pages_per_night*a.minutes_per_page:.0f}\ntotal_reading_hours: {a.pages*a.minutes_per_page/60:.1f}"


def main():
    p = argparse.ArgumentParser(description='Bedtime reading time to finish a chapter book')
    p.add_argument("--pages", type=int, default=180, help='Book pages')
    p.add_argument("--pages-per-night", type=float, default=12, help='Pages read per night')
    p.add_argument("--minutes-per-page", type=float, default=1.5, help='Minutes per page')
    a = p.parse_args()
    print(run(a))


if __name__ == "__main__":
    main()
