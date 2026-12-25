#!/usr/bin/env python3
# freight_cost_per_km.py
# Source: original (written for this reference collection; not collected from an external project)
# Author: ai-agents-complete-reference contributors
# Licence: MIT
# Source URL: none (original work)
# Usage: python3 freight_cost_per_km.py --help
# Safety: local only; no network, no deletion, no external commands, no secrets;
#         print-only, writes nothing.
"""Freight cost breakdown per kilometre and per tonne-km.

Usage: python3 freight_cost_per_km.py [--help] [options]
Runs with sensible demo defaults when called with no arguments.
Safety: offline, standard library only, print-only; no network, no
deletion, no secrets, and no writing outside stdout.
"""
import argparse


def run(a):
    return f"cost_per_km: {a.total_cost/a.distance_km:.2f}\ncost_per_tonne_km: {a.total_cost/(a.distance_km*a.tonnes):.4f}\ncost_per_tonne: {a.total_cost/a.tonnes:.2f}"


def main():
    p = argparse.ArgumentParser(description='Freight cost breakdown per kilometre and per tonne-km')
    p.add_argument("--distance-km", type=float, default=850, help='Distance km')
    p.add_argument("--total-cost", type=float, default=1700, help='Total freight cost')
    p.add_argument("--tonnes", type=float, default=12, help='Load tonnes')
    a = p.parse_args()
    print(run(a))


if __name__ == "__main__":
    main()
