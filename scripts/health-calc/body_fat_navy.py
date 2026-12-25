#!/usr/bin/env python3
# body_fat_navy.py
# Source: original (written for this reference collection; not collected from an external project)
# Author: ai-agents-complete-reference contributors
# Licence: MIT
# Source URL: none (original work)
# Usage: python3 body_fat_navy.py --help
# Safety: local only; no network, no deletion, no external commands, no secrets;
#         print-only, writes nothing.
"""Body-fat estimate by the US Navy circumference method (male).

Usage: python3 body_fat_navy.py [--help] [options]
Runs with sensible demo defaults when called with no arguments.
Safety: offline, standard library only, print-only; no network, no
deletion, no secrets, and no writing outside stdout.
"""
import argparse


def run(a):
    import math
    bf=495/(1.0324-0.19077*math.log10(a.waist_cm-a.neck_cm)+0.15456*math.log10(a.height_cm))-450
    return f"body_fat_percent_estimate: {bf:.1f}\nnote: circumference estimate, not a medical measurement"


def main():
    p = argparse.ArgumentParser(description='Body-fat estimate by the US Navy circumference method (male)')
    p.add_argument("--waist-cm", type=float, default=88, help='Waist circumference cm')
    p.add_argument("--neck-cm", type=float, default=38, help='Neck circumference cm')
    p.add_argument("--height-cm", type=float, default=175, help='Height cm')
    a = p.parse_args()
    print(run(a))


if __name__ == "__main__":
    main()
