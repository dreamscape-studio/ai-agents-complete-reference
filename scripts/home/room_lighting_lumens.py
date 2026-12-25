#!/usr/bin/env python3
# room_lighting_lumens.py
# Source: original (written for this reference collection; not collected from an external project)
# Author: ai-agents-complete-reference contributors
# Licence: MIT
# Source URL: none (original work)
# Usage: python3 room_lighting_lumens.py --help
# Safety: local only; no network, no deletion, no external commands, no secrets;
#         print-only, writes nothing.
"""Lumens and bulbs needed for a room.

Usage: python3 room_lighting_lumens.py [--help] [options]
Runs with sensible demo defaults when called with no arguments.
Safety: offline, standard library only, print-only; no network, no
deletion, no secrets, and no writing outside stdout.
"""
import argparse


def run(a):
    import math
    lumens=a.area_m2*a.lux_target
    return f"lumens_needed: {lumens:.0f}\nbulbs_needed: {math.ceil(lumens/a.lumens_per_bulb)}"


def main():
    p = argparse.ArgumentParser(description='Lumens and bulbs needed for a room')
    p.add_argument("--area-m2", type=float, default=20, help='Room area m2')
    p.add_argument("--lux-target", type=float, default=300, help='Target lux')
    p.add_argument("--lumens-per-bulb", type=float, default=1100, help='Lumens per bulb')
    a = p.parse_args()
    print(run(a))


if __name__ == "__main__":
    main()
