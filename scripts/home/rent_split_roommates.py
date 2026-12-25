#!/usr/bin/env python3
# rent_split_roommates.py
# Source: original (written for this reference collection; not collected from an external project)
# Author: ai-agents-complete-reference contributors
# Licence: MIT
# Source URL: none (original work)
# Usage: python3 rent_split_roommates.py --help
# Safety: local only; no network, no deletion, no external commands, no secrets;
#         print-only, writes nothing.
"""Split rent by room size share.

Usage: python3 rent_split_roommates.py [--help] [options]
Runs with sensible demo defaults when called with no arguments.
Safety: offline, standard library only, print-only; no network, no
deletion, no secrets, and no writing outside stdout.
"""
import argparse


def run(a):
    areas=[float(x) for x in a.room_areas.split(",")]; total=sum(areas)
    shares=[round(a.rent*x/total,2) for x in areas]
    return f"rooms: {len(areas)}\nshares: {shares}\ntotal_check: {sum(shares):.2f}"


def main():
    p = argparse.ArgumentParser(description='Split rent by room size share')
    p.add_argument("--rent", type=float, default=1800, help='Total rent')
    p.add_argument("--room-areas", type=str, default='16,12,10', help='Room areas m2 comma list')
    a = p.parse_args()
    print(run(a))


if __name__ == "__main__":
    main()
