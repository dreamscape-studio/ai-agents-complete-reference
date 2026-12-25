#!/usr/bin/env python3
# airport_arrival_time.py
# Source: original (written for this reference collection; not collected from an external project)
# Author: ai-agents-complete-reference contributors
# Licence: MIT
# Source URL: none (original work)
# Usage: python3 airport_arrival_time.py --help
# Safety: local only; no network, no deletion, no external commands, no secrets;
#         print-only, writes nothing.
"""When to leave for the airport.

Usage: python3 airport_arrival_time.py [--help] [options]
Runs with sensible demo defaults when called with no arguments.
Safety: offline, standard library only, print-only; no network, no
deletion, no secrets, and no writing outside stdout.
"""
import argparse


def run(a):
    leave=(a.flight_hour*60-a.drive_minutes-a.buffer_hours*60)%(24*60)
    return f"leave_home_at: {int(leave//60):02d}:{int(leave%60):02d}\ntotal_lead_hours: {(a.drive_minutes/60+a.buffer_hours):.2f}"


def main():
    p = argparse.ArgumentParser(description='When to leave for the airport')
    p.add_argument("--flight-hour", type=float, default=14.5, help='Flight departure hour decimal')
    p.add_argument("--drive-minutes", type=float, default=55, help='Drive to airport minutes')
    p.add_argument("--buffer-hours", type=float, default=2, help='Airport buffer hours')
    a = p.parse_args()
    print(run(a))


if __name__ == "__main__":
    main()
