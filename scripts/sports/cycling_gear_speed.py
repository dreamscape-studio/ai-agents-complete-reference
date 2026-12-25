#!/usr/bin/env python3
# cycling_gear_speed.py
# Source: original (written for this reference collection; not collected from an external project)
# Author: ai-agents-complete-reference contributors
# Licence: MIT
# Source URL: none (original work)
# Usage: python3 cycling_gear_speed.py --help
# Safety: local only; no network, no deletion, no external commands, no secrets;
#         print-only, writes nothing.
"""Cycling speed from cadence and gear ratio.

Usage: python3 cycling_gear_speed.py [--help] [options]
Runs with sensible demo defaults when called with no arguments.
Safety: offline, standard library only, print-only; no network, no
deletion, no secrets, and no writing outside stdout.
"""
import argparse


def run(a):
    ratio=a.chainring/a.cog; speed=a.cadence_rpm*ratio*a.wheel_circumference_m*60/1000
    return f"gear_ratio: {ratio:.2f}\nspeed_kmh: {speed:.1f}"


def main():
    p = argparse.ArgumentParser(description='Cycling speed from cadence and gear ratio')
    p.add_argument("--cadence-rpm", type=float, default=85, help='Pedal cadence rpm')
    p.add_argument("--chainring", type=int, default=50, help='Chainring teeth')
    p.add_argument("--cog", type=int, default=17, help='Rear cog teeth')
    p.add_argument("--wheel-circumference-m", type=float, default=2.1, help='Wheel circumference m')
    a = p.parse_args()
    print(run(a))


if __name__ == "__main__":
    main()
