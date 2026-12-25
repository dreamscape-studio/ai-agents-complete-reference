#!/usr/bin/env python3
# carton_packing_count.py
# Source: original (written for this reference collection; not collected from an external project)
# Author: ai-agents-complete-reference contributors
# Licence: MIT
# Source URL: none (original work)
# Usage: python3 carton_packing_count.py --help
# Safety: local only; no network, no deletion, no external commands, no secrets;
#         print-only, writes nothing.
"""Units that fit in a carton by volume with packing efficiency.

Usage: python3 carton_packing_count.py [--help] [options]
Runs with sensible demo defaults when called with no arguments.
Safety: offline, standard library only, print-only; no network, no
deletion, no secrets, and no writing outside stdout.
"""
import argparse


def run(a):
    import math
    count=math.floor(a.carton_litres*a.efficiency/a.unit_litres)
    return f"units_per_carton: {count}\nused_litres: {count*a.unit_litres:.1f}\nvoid_litres: {a.carton_litres-count*a.unit_litres:.1f}"


def main():
    p = argparse.ArgumentParser(description='Units that fit in a carton by volume with packing efficiency')
    p.add_argument("--carton-litres", type=float, default=60, help='Carton volume litres')
    p.add_argument("--unit-litres", type=float, default=1.8, help='Unit volume litres')
    p.add_argument("--efficiency", type=float, default=0.85, help='Packing efficiency 0 to 1')
    a = p.parse_args()
    print(run(a))


if __name__ == "__main__":
    main()
