#!/usr/bin/env python3
# jump_height_flight_time.py
# Source: original (written for this reference collection; not collected from an external project)
# Author: ai-agents-complete-reference contributors
# Licence: MIT
# Source URL: none (original work)
# Usage: python3 jump_height_flight_time.py --help
# Safety: local only; no network, no deletion, no external commands, no secrets;
#         print-only, writes nothing.
"""Jump height from flight time.

Usage: python3 jump_height_flight_time.py [--help] [options]
Runs with sensible demo defaults when called with no arguments.
Safety: offline, standard library only, print-only; no network, no
deletion, no secrets, and no writing outside stdout.
"""
import argparse


def run(a):
    h=9.81*a.flight_seconds**2/8
    return f"jump_height_m: {h:.3f}\njump_height_cm: {h*100:.1f}"


def main():
    p = argparse.ArgumentParser(description='Jump height from flight time')
    p.add_argument("--flight-seconds", type=float, default=0.62, help='Time in the air seconds')
    a = p.parse_args()
    print(run(a))


if __name__ == "__main__":
    main()
