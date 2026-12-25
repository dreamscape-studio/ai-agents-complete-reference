#!/usr/bin/env python3
# paint_coverage_rooms.py
# Source: original (written for this reference collection; not collected from an external project)
# Author: ai-agents-complete-reference contributors
# Licence: MIT
# Source URL: none (original work)
# Usage: python3 paint_coverage_rooms.py --help
# Safety: local only; no network, no deletion, no external commands, no secrets;
#         print-only, writes nothing.
"""Paint litres for walls with coats and openings deducted.

Usage: python3 paint_coverage_rooms.py [--help] [options]
Runs with sensible demo defaults when called with no arguments.
Safety: offline, standard library only, print-only; no network, no
deletion, no secrets, and no writing outside stdout.
"""
import argparse


def run(a):
    net=a.wall_area_m2-a.openings_m2; litres=net*a.coats/a.coverage_m2_per_litre
    import math
    return f"net_wall_area_m2: {net:.1f}\nlitres_needed: {litres:.1f}\ncans_5l: {math.ceil(litres/5)}"


def main():
    p = argparse.ArgumentParser(description='Paint litres for walls with coats and openings deducted')
    p.add_argument("--wall-area-m2", type=float, default=86, help='Wall area m2')
    p.add_argument("--openings-m2", type=float, default=12, help='Doors and windows m2')
    p.add_argument("--coverage-m2-per-litre", type=float, default=10, help='Coverage per litre')
    p.add_argument("--coats", type=int, default=2, help='Coats')
    a = p.parse_args()
    print(run(a))


if __name__ == "__main__":
    main()
