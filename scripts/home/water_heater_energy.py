#!/usr/bin/env python3
# water_heater_energy.py
# Source: original (written for this reference collection; not collected from an external project)
# Author: ai-agents-complete-reference contributors
# Licence: MIT
# Source URL: none (original work)
# Usage: python3 water_heater_energy.py --help
# Safety: local only; no network, no deletion, no external commands, no secrets;
#         print-only, writes nothing.
"""Energy to heat a tank of water.

Usage: python3 water_heater_energy.py [--help] [options]
Runs with sensible demo defaults when called with no arguments.
Safety: offline, standard library only, print-only; no network, no
deletion, no secrets, and no writing outside stdout.
"""
import argparse


def run(a):
    kwh=a.litres*4.186*(a.to_c-a.from_c)/3600/a.efficiency
    return f"temperature_rise_c: {a.to_c-a.from_c:.0f}\nenergy_kwh: {kwh:.2f}"


def main():
    p = argparse.ArgumentParser(description='Energy to heat a tank of water')
    p.add_argument("--litres", type=float, default=150, help='Water litres')
    p.add_argument("--from-c", type=float, default=15, help='Inlet temperature C')
    p.add_argument("--to-c", type=float, default=60, help='Target temperature C')
    p.add_argument("--efficiency", type=float, default=0.9, help='Heater efficiency 0-1')
    a = p.parse_args()
    print(run(a))


if __name__ == "__main__":
    main()
