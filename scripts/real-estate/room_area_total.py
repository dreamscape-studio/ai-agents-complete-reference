#!/usr/bin/env python3
# room_area_total.py
# Source: original (written for this reference collection; not collected from an external project)
# Author: ai-agents-complete-reference contributors
# Licence: MIT
# Source URL: none (original work)
# Usage: python3 room_area_total.py --help
# Safety: local only; no network, no deletion, no external commands, no secrets;
#         print-only, writes nothing.
"""Total floor area from room dimensions list.

Usage: python3 room_area_total.py [--help] [options]
Runs with sensible demo defaults when called with no arguments.
Safety: offline, standard library only, print-only; no network, no
deletion, no secrets, and no writing outside stdout.
"""
import argparse


def run(a):
    areas=[]
    for part in a.rooms.split(","):
        l,w=part.lower().split("x"); areas.append(float(l)*float(w))
    return f"rooms: {len(areas)}\nareas_m2: {[round(x,1) for x in areas]}\ntotal_area_m2: {sum(areas):.1f}"


def main():
    p = argparse.ArgumentParser(description='Total floor area from room dimensions list')
    p.add_argument("--rooms", type=str, default='4x3.5,3x3,5x4,2x2.5', help='Rooms as LxW comma list in metres')
    a = p.parse_args()
    print(run(a))


if __name__ == "__main__":
    main()
