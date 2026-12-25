#!/usr/bin/env python3
# harvest_moisture_shrink.py
# Source: original (written for this reference collection; not collected from an external project)
# Author: ai-agents-complete-reference contributors
# Licence: MIT
# Source URL: none (original work)
# Usage: python3 harvest_moisture_shrink.py --help
# Safety: local only; no network, no deletion, no external commands, no secrets;
#         print-only, writes nothing.
"""Weight after drying grain to a target moisture.

Usage: python3 harvest_moisture_shrink.py [--help] [options]
Runs with sensible demo defaults when called with no arguments.
Safety: offline, standard library only, print-only; no network, no
deletion, no secrets, and no writing outside stdout.
"""
import argparse


def run(a):
    dry=a.wet_kg*(100-a.moisture)/(100-a.target_moisture)
    return f"dried_weight_kg: {dry:.0f}\nshrink_kg: {a.wet_kg-dry:.0f}\nshrink_percent: {(a.wet_kg-dry)/a.wet_kg*100:.1f}"


def main():
    p = argparse.ArgumentParser(description='Weight after drying grain to a target moisture')
    p.add_argument("--wet-kg", type=float, default=10000, help='Harvest weight kg')
    p.add_argument("--moisture", type=float, default=18, help='Harvest moisture percent')
    p.add_argument("--target-moisture", type=float, default=14, help='Target moisture percent')
    a = p.parse_args()
    print(run(a))


if __name__ == "__main__":
    main()
