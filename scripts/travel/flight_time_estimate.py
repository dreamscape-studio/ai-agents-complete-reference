#!/usr/bin/env python3
# flight_time_estimate.py
# Source: original (written for this reference collection; not collected from an external project)
# Author: ai-agents-complete-reference contributors
# Licence: MIT
# Source URL: none (original work)
# Usage: python3 flight_time_estimate.py --help
# Safety: local only; no network, no deletion, no external commands, no secrets;
#         print-only, writes nothing.
"""Flight duration estimate from distance, speed and layover.

Usage: python3 flight_time_estimate.py [--help] [options]
Runs with sensible demo defaults when called with no arguments.
Safety: offline, standard library only, print-only; no network, no
deletion, no secrets, and no writing outside stdout.
"""
import argparse


def run(a):
    air=a.distance_km/a.cruise_kmh+0.5
    return f"air_time_hours_estimate: {air:.2f}\ntotal_journey_hours: {air+a.layover_hours:.2f}"


def main():
    p = argparse.ArgumentParser(description='Flight duration estimate from distance, speed and layover')
    p.add_argument("--distance-km", type=float, default=3400, help='Flight distance km')
    p.add_argument("--cruise-kmh", type=float, default=850, help='Cruise speed km/h')
    p.add_argument("--layover-hours", type=float, default=1.5, help='Layover hours')
    a = p.parse_args()
    print(run(a))


if __name__ == "__main__":
    main()
