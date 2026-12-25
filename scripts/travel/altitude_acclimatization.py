#!/usr/bin/env python3
# altitude_acclimatization.py
# Source: original (written for this reference collection; not collected from an external project)
# Author: ai-agents-complete-reference contributors
# Licence: MIT
# Source URL: none (original work)
# Usage: python3 altitude_acclimatization.py --help
# Safety: local only; no network, no deletion, no external commands, no secrets;
#         print-only, writes nothing.
"""Acclimatization nights suggested above 2500 m.

Usage: python3 altitude_acclimatization.py [--help] [options]
Runs with sensible demo defaults when called with no arguments.
Safety: offline, standard library only, print-only; no network, no
deletion, no secrets, and no writing outside stdout.
"""
import argparse


def run(a):
    gain=max(0.0,a.target_altitude_m-2500)
    nights=gain/500
    return f"altitude_gain_m: {a.target_altitude_m-a.start_altitude_m:.0f}\nextra_acclimatization_nights_estimate: {nights:.1f}\nnote: general guideline only, not medical advice"


def main():
    p = argparse.ArgumentParser(description='Acclimatization nights suggested above 2500 m')
    p.add_argument("--target-altitude-m", type=float, default=4200, help='Target sleeping altitude m')
    p.add_argument("--start-altitude-m", type=float, default=1400, help='Starting altitude m')
    a = p.parse_args()
    print(run(a))


if __name__ == "__main__":
    main()
