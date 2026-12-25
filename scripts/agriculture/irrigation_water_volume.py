#!/usr/bin/env python3
# irrigation_water_volume.py
# Source: original (written for this reference collection; not collected from an external project)
# Author: ai-agents-complete-reference contributors
# Licence: MIT
# Source URL: none (original work)
# Usage: python3 irrigation_water_volume.py --help
# Safety: local only; no network, no deletion, no external commands, no secrets;
#         print-only, writes nothing.
"""Irrigation volume for a depth of water over a field.

Usage: python3 irrigation_water_volume.py [--help] [options]
Runs with sensible demo defaults when called with no arguments.
Safety: offline, standard library only, print-only; no network, no
deletion, no secrets, and no writing outside stdout.
"""
import argparse


def run(a):
    net=a.hectares*10000*a.depth_mm/1000; gross=net/a.efficiency
    return f"net_volume_m3: {net:.0f}\ngross_volume_m3: {gross:.0f}\ngross_litres: {gross*1000:.0f}"


def main():
    p = argparse.ArgumentParser(description='Irrigation volume for a depth of water over a field')
    p.add_argument("--hectares", type=float, default=5, help='Hectares')
    p.add_argument("--depth-mm", type=float, default=25, help='Water depth mm')
    p.add_argument("--efficiency", type=float, default=0.85, help='Application efficiency 0 to 1')
    a = p.parse_args()
    print(run(a))


if __name__ == "__main__":
    main()
