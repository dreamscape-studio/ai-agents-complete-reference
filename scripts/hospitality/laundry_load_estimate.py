#!/usr/bin/env python3
# laundry_load_estimate.py
# Source: original (written for this reference collection; not collected from an external project)
# Author: ai-agents-complete-reference contributors
# Licence: MIT
# Source URL: none (original work)
# Usage: python3 laundry_load_estimate.py --help
# Safety: local only; no network, no deletion, no external commands, no secrets;
#         print-only, writes nothing.
"""Daily laundry weight from occupied rooms.

Usage: python3 laundry_load_estimate.py [--help] [options]
Runs with sensible demo defaults when called with no arguments.
Safety: offline, standard library only, print-only; no network, no
deletion, no secrets, and no writing outside stdout.
"""
import argparse


def run(a):
    import math
    total=a.occupied_rooms*a.kg_per_room
    return f"laundry_kg_per_day: {total:.0f}\nwasher_loads: {math.ceil(total/a.machine_kg)}"


def main():
    p = argparse.ArgumentParser(description='Daily laundry weight from occupied rooms')
    p.add_argument("--occupied-rooms", type=int, default=94, help='Occupied rooms')
    p.add_argument("--kg-per-room", type=float, default=3.2, help='Laundry kg per room')
    p.add_argument("--machine-kg", type=float, default=25, help='Washer capacity kg')
    a = p.parse_args()
    print(run(a))


if __name__ == "__main__":
    main()
