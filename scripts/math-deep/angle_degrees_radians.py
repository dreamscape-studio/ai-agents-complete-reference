#!/usr/bin/env python3
# angle_degrees_radians.py
# Source: original (written for this reference collection; not collected from an external project)
# Author: ai-agents-complete-reference contributors
# Licence: MIT
# Source URL: none (original work)
# Usage: python3 angle_degrees_radians.py --help
# Safety: local only; no network, no deletion, no external commands, no secrets;
#         print-only, writes nothing.
"""Convert angles between degrees, radians and gradians.

Usage: python3 angle_degrees_radians.py [--help] [options]
Runs with sensible demo defaults when called with no arguments.
Safety: offline, standard library only, print-only; no network, no
deletion, no secrets, and no writing outside stdout.
"""
import argparse


def run(a):
    import math
    rad=math.radians(a.degrees)
    return f"degrees: {a.degrees}\nradians: {rad:.6f}\ngradians: {a.degrees*200/180:.2f}\nsin: {math.sin(rad):.4f}\ncos: {math.cos(rad):.4f}\ntan: {math.tan(rad):.4f}"


def main():
    p = argparse.ArgumentParser(description='Convert angles between degrees, radians and gradians')
    p.add_argument("--degrees", type=float, default=135, help='Angle in degrees')
    a = p.parse_args()
    print(run(a))


if __name__ == "__main__":
    main()
