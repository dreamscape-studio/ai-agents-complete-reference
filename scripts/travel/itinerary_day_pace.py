#!/usr/bin/env python3
# itinerary_day_pace.py
# Source: original (written for this reference collection; not collected from an external project)
# Author: ai-agents-complete-reference contributors
# Licence: MIT
# Source URL: none (original work)
# Usage: python3 itinerary_day_pace.py --help
# Safety: local only; no network, no deletion, no external commands, no secrets;
#         print-only, writes nothing.
"""Sightseeing pace: stops per day and time per stop.

Usage: python3 itinerary_day_pace.py [--help] [options]
Runs with sensible demo defaults when called with no arguments.
Safety: offline, standard library only, print-only; no network, no
deletion, no secrets, and no writing outside stdout.
"""
import argparse


def run(a):
    per_day=a.places/a.days
    return f"places_per_day: {per_day:.1f}\nhours_per_place_including_travel: {a.hours_per_day/per_day:.2f}"


def main():
    p = argparse.ArgumentParser(description='Sightseeing pace: stops per day and time per stop')
    p.add_argument("--places", type=int, default=22, help='Places to visit')
    p.add_argument("--days", type=int, default=6, help='Days available')
    p.add_argument("--hours-per-day", type=float, default=9, help='Sightseeing hours per day')
    a = p.parse_args()
    print(run(a))


if __name__ == "__main__":
    main()
