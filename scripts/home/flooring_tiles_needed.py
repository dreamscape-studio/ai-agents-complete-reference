#!/usr/bin/env python3
# flooring_tiles_needed.py
# Source: original (written for this reference collection; not collected from an external project)
# Author: ai-agents-complete-reference contributors
# Licence: MIT
# Source URL: none (original work)
# Usage: python3 flooring_tiles_needed.py --help
# Safety: local only; no network, no deletion, no external commands, no secrets;
#         print-only, writes nothing.
"""Tiles needed for a floor with waste allowance.

Usage: python3 flooring_tiles_needed.py [--help] [options]
Runs with sensible demo defaults when called with no arguments.
Safety: offline, standard library only, print-only; no network, no
deletion, no secrets, and no writing outside stdout.
"""
import argparse


def run(a):
    import math
    tile_m2=(a.tile_cm/100)**2; count=math.ceil(a.floor_m2*(1+a.waste_percent/100)/tile_m2)
    return f"tile_area_m2: {tile_m2:.2f}\ntiles_needed_with_waste: {count}\nboxes_of_4: {math.ceil(count/4)}"


def main():
    p = argparse.ArgumentParser(description='Tiles needed for a floor with waste allowance')
    p.add_argument("--floor-m2", type=float, default=24, help='Floor area m2')
    p.add_argument("--tile-cm", type=float, default=60, help='Square tile side cm')
    p.add_argument("--waste-percent", type=float, default=10, help='Waste percent')
    a = p.parse_args()
    print(run(a))


if __name__ == "__main__":
    main()
