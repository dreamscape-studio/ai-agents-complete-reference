#!/usr/bin/env python3
# container_utilization.py
# Source: original (written for this reference collection; not collected from an external project)
# Author: ai-agents-complete-reference contributors
# Licence: MIT
# Source URL: none (original work)
# Usage: python3 container_utilization.py --help
# Safety: local only; no network, no deletion, no external commands, no secrets;
#         print-only, writes nothing.
"""Container volume and weight utilization.

Usage: python3 container_utilization.py [--help] [options]
Runs with sensible demo defaults when called with no arguments.
Safety: offline, standard library only, print-only; no network, no
deletion, no secrets, and no writing outside stdout.
"""
import argparse


def run(a):
    return f"volume_utilization_percent: {a.cargo_m3/a.capacity_m3*100:.1f}\nweight_utilization_percent: {a.cargo_kg/a.max_kg*100:.1f}\nfree_volume_m3: {a.capacity_m3-a.cargo_m3:.1f}"


def main():
    p = argparse.ArgumentParser(description='Container volume and weight utilization')
    p.add_argument("--cargo-m3", type=float, default=52, help='Cargo volume cubic metres')
    p.add_argument("--capacity-m3", type=float, default=67, help='Container capacity cubic metres')
    p.add_argument("--cargo-kg", type=float, default=21000, help='Cargo weight kg')
    p.add_argument("--max-kg", type=float, default=28000, help='Max payload kg')
    a = p.parse_args()
    print(run(a))


if __name__ == "__main__":
    main()
