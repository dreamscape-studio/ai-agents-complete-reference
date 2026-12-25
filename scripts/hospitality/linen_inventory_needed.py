#!/usr/bin/env python3
# linen_inventory_needed.py
# Source: original (written for this reference collection; not collected from an external project)
# Author: ai-agents-complete-reference contributors
# Licence: MIT
# Source URL: none (original work)
# Usage: python3 linen_inventory_needed.py --help
# Safety: local only; no network, no deletion, no external commands, no secrets;
#         print-only, writes nothing.
"""Linen par stock for rooms in rotation.

Usage: python3 linen_inventory_needed.py [--help] [options]
Runs with sensible demo defaults when called with no arguments.
Safety: offline, standard library only, print-only; no network, no
deletion, no secrets, and no writing outside stdout.
"""
import argparse


def run(a):
    total=a.rooms*a.sets_per_room*a.par_level
    return f"total_sets_needed: {total:.0f}\nsets_in_rooms: {a.rooms*a.sets_per_room:.0f}\nsets_in_laundry_and_store: {total-a.rooms*a.sets_per_room:.0f}"


def main():
    p = argparse.ArgumentParser(description='Linen par stock for rooms in rotation')
    p.add_argument("--rooms", type=int, default=120, help='Rooms')
    p.add_argument("--sets-per-room", type=float, default=1, help='Sets in use per room')
    p.add_argument("--par-level", type=float, default=3, help='Par levels kept')
    a = p.parse_args()
    print(run(a))


if __name__ == "__main__":
    main()
