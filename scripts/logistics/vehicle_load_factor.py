#!/usr/bin/env python3
# vehicle_load_factor.py
# Source: original (written for this reference collection; not collected from an external project)
# Author: ai-agents-complete-reference contributors
# Licence: MIT
# Source URL: none (original work)
# Usage: python3 vehicle_load_factor.py --help
# Safety: local only; no network, no deletion, no external commands, no secrets;
#         print-only, writes nothing.
"""Vehicle load factor by weight and volume.

Usage: python3 vehicle_load_factor.py [--help] [options]
Runs with sensible demo defaults when called with no arguments.
Safety: offline, standard library only, print-only; no network, no
deletion, no secrets, and no writing outside stdout.
"""
import argparse


def run(a):
    w=a.load_kg/a.capacity_kg*100; v=a.load_m3/a.capacity_m3*100
    return f"weight_load_factor_percent: {w:.1f}\nvolume_load_factor_percent: {v:.1f}\nlimiting_factor: {'weight' if w>v else 'volume'}"


def main():
    p = argparse.ArgumentParser(description='Vehicle load factor by weight and volume')
    p.add_argument("--load-kg", type=float, default=8200, help='Load weight kg')
    p.add_argument("--capacity-kg", type=float, default=12000, help='Capacity kg')
    p.add_argument("--load-m3", type=float, default=38, help='Load volume m3')
    p.add_argument("--capacity-m3", type=float, default=55, help='Capacity m3')
    a = p.parse_args()
    print(run(a))


if __name__ == "__main__":
    main()
