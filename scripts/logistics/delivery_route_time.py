#!/usr/bin/env python3
# delivery_route_time.py
# Source: original (written for this reference collection; not collected from an external project)
# Author: ai-agents-complete-reference contributors
# Licence: MIT
# Source URL: none (original work)
# Usage: python3 delivery_route_time.py --help
# Safety: local only; no network, no deletion, no external commands, no secrets;
#         print-only, writes nothing.
"""Route duration from stops, drive time and service time.

Usage: python3 delivery_route_time.py [--help] [options]
Runs with sensible demo defaults when called with no arguments.
Safety: offline, standard library only, print-only; no network, no
deletion, no secrets, and no writing outside stdout.
"""
import argparse


def run(a):
    total=a.drive_minutes+a.stops*a.service_minutes
    return f"service_total_minutes: {a.stops*a.service_minutes:.0f}\nroute_total_hours: {total/60:.2f}\nminutes_per_stop_all_in: {total/a.stops:.1f}"


def main():
    p = argparse.ArgumentParser(description='Route duration from stops, drive time and service time')
    p.add_argument("--stops", type=int, default=18, help='Delivery stops')
    p.add_argument("--drive-minutes", type=float, default=240, help='Total driving minutes')
    p.add_argument("--service-minutes", type=float, default=8, help='Minutes per stop')
    a = p.parse_args()
    print(run(a))


if __name__ == "__main__":
    main()
