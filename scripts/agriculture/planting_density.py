#!/usr/bin/env python3
# planting_density.py
# Source: original (written for this reference collection; not collected from an external project)
# Author: ai-agents-complete-reference contributors
# Licence: MIT
# Source URL: none (original work)
# Usage: python3 planting_density.py --help
# Safety: local only; no network, no deletion, no external commands, no secrets;
#         print-only, writes nothing.
"""Plant population from row and plant spacing.

Usage: python3 planting_density.py [--help] [options]
Runs with sensible demo defaults when called with no arguments.
Safety: offline, standard library only, print-only; no network, no
deletion, no secrets, and no writing outside stdout.
"""
import argparse


def run(a):
    per_m2=1/(a.row_spacing_m*a.plant_spacing_m)
    return f"plants_per_m2: {per_m2:.2f}\nplants_per_hectare: {per_m2*10000:.0f}"


def main():
    p = argparse.ArgumentParser(description='Plant population from row and plant spacing')
    p.add_argument("--row-spacing-m", type=float, default=0.75, help='Row spacing m')
    p.add_argument("--plant-spacing-m", type=float, default=0.25, help='Plant spacing in row m')
    a = p.parse_args()
    print(run(a))


if __name__ == "__main__":
    main()
