#!/usr/bin/env python3
# vo2max_cooper.py
# Source: original (written for this reference collection; not collected from an external project)
# Author: ai-agents-complete-reference contributors
# Licence: MIT
# Source URL: none (original work)
# Usage: python3 vo2max_cooper.py --help
# Safety: local only; no network, no deletion, no external commands, no secrets;
#         print-only, writes nothing.
"""VO2 max estimate from the Cooper 12-minute run.

Usage: python3 vo2max_cooper.py [--help] [options]
Runs with sensible demo defaults when called with no arguments.
Safety: offline, standard library only, print-only; no network, no
deletion, no secrets, and no writing outside stdout.
"""
import argparse


def run(a):
    vo2=(a.distance_m-504.9)/44.73
    return f"vo2max_ml_kg_min_estimate: {vo2:.1f}\npace_per_km_min: {12/(a.distance_m/1000):.2f}"


def main():
    p = argparse.ArgumentParser(description='VO2 max estimate from the Cooper 12-minute run')
    p.add_argument("--distance-m", type=float, default=2800, help='Distance covered in 12 minutes, metres')
    a = p.parse_args()
    print(run(a))


if __name__ == "__main__":
    main()
