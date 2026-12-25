#!/usr/bin/env python3
# ideal_weight_devine.py
# Source: original (written for this reference collection; not collected from an external project)
# Author: ai-agents-complete-reference contributors
# Licence: MIT
# Source URL: none (original work)
# Usage: python3 ideal_weight_devine.py --help
# Safety: local only; no network, no deletion, no external commands, no secrets;
#         print-only, writes nothing.
"""Devine ideal body weight from height.

Usage: python3 ideal_weight_devine.py [--help] [options]
Runs with sensible demo defaults when called with no arguments.
Safety: offline, standard library only, print-only; no network, no
deletion, no secrets, and no writing outside stdout.
"""
import argparse


def run(a):
    inches_over_5ft=max(0.0,a.height_cm/2.54-60)
    base=50 if a.sex.lower().startswith("m") else 45.5
    ideal=base+2.3*inches_over_5ft
    return f"ideal_weight_kg: {ideal:.1f}\nrange_plus_minus_10_percent: {ideal*0.9:.1f} to {ideal*1.1:.1f}"


def main():
    p = argparse.ArgumentParser(description='Devine ideal body weight from height')
    p.add_argument("--height-cm", type=float, default=175, help='Height in cm')
    p.add_argument("--sex", type=str, default='male', help='male or female')
    a = p.parse_args()
    print(run(a))


if __name__ == "__main__":
    main()
