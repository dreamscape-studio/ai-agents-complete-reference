#!/usr/bin/env python3
# greenhouse_plants_capacity.py
# Source: original (written for this reference collection; not collected from an external project)
# Author: ai-agents-complete-reference contributors
# Licence: MIT
# Source URL: none (original work)
# Usage: python3 greenhouse_plants_capacity.py --help
# Safety: local only; no network, no deletion, no external commands, no secrets;
#         print-only, writes nothing.
"""Plants that fit a greenhouse at a spacing grid.

Usage: python3 greenhouse_plants_capacity.py [--help] [options]
Runs with sensible demo defaults when called with no arguments.
Safety: offline, standard library only, print-only; no network, no
deletion, no secrets, and no writing outside stdout.
"""
import argparse


def run(a):
    area=a.length_m*a.width_m*a.usable; plants=area/(a.spacing_m**2)
    return f"usable_area_m2: {area:.0f}\nplant_capacity: {plants:.0f}"


def main():
    p = argparse.ArgumentParser(description='Plants that fit a greenhouse at a spacing grid')
    p.add_argument("--length-m", type=float, default=30, help='Greenhouse length m')
    p.add_argument("--width-m", type=float, default=9, help='Greenhouse width m')
    p.add_argument("--spacing-m", type=float, default=0.5, help='Plant spacing m')
    p.add_argument("--usable", type=float, default=0.8, help='Usable area fraction')
    a = p.parse_args()
    print(run(a))


if __name__ == "__main__":
    main()
