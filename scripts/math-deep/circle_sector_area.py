#!/usr/bin/env python3
# circle_sector_area.py
# Source: original (written for this reference collection; not collected from an external project)
# Author: ai-agents-complete-reference contributors
# Licence: MIT
# Source URL: none (original work)
# Usage: python3 circle_sector_area.py --help
# Safety: local only; no network, no deletion, no external commands, no secrets;
#         print-only, writes nothing.
"""Circle sector area and arc length.

Usage: python3 circle_sector_area.py [--help] [options]
Runs with sensible demo defaults when called with no arguments.
Safety: offline, standard library only, print-only; no network, no
deletion, no secrets, and no writing outside stdout.
"""
import argparse


def run(a):
    import math
    frac=a.angle_degrees/360; area=math.pi*a.radius**2*frac; arc=2*math.pi*a.radius*frac
    return f"sector_area: {area:.2f}\narc_length: {arc:.2f}\nfull_circle_area: {math.pi*a.radius**2:.2f}"


def main():
    p = argparse.ArgumentParser(description='Circle sector area and arc length')
    p.add_argument("--radius", type=float, default=10, help='Radius')
    p.add_argument("--angle-degrees", type=float, default=72, help='Sector angle degrees')
    a = p.parse_args()
    print(run(a))


if __name__ == "__main__":
    main()
