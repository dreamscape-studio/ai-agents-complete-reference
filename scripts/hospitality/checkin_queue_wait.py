#!/usr/bin/env python3
# checkin_queue_wait.py
# Source: original (written for this reference collection; not collected from an external project)
# Author: ai-agents-complete-reference contributors
# Licence: MIT
# Source URL: none (original work)
# Usage: python3 checkin_queue_wait.py --help
# Safety: local only; no network, no deletion, no external commands, no secrets;
#         print-only, writes nothing.
"""Average check-in wait by a simple queue estimate.

Usage: python3 checkin_queue_wait.py [--help] [options]
Runs with sensible demo defaults when called with no arguments.
Safety: offline, standard library only, print-only; no network, no
deletion, no secrets, and no writing outside stdout.
"""
import argparse


def run(a):
    capacity=a.desks*60/a.minutes_per_guest; util=a.arrivals_per_hour/capacity
    wait=(util/(1-util))*(a.minutes_per_guest/a.desks) if util<1 else float("inf")
    return f"desk_capacity_per_hour: {capacity:.0f}\nutilization_percent: {util*100:.0f}\naverage_wait_minutes_estimate: {wait:.1f}"


def main():
    p = argparse.ArgumentParser(description='Average check-in wait by a simple queue estimate')
    p.add_argument("--arrivals-per-hour", type=float, default=26, help='Guest arrivals per hour')
    p.add_argument("--desks", type=int, default=3, help='Check-in desks')
    p.add_argument("--minutes-per-guest", type=float, default=5, help='Minutes per check-in')
    a = p.parse_args()
    print(run(a))


if __name__ == "__main__":
    main()
