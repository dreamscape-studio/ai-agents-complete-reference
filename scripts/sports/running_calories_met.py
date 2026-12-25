#!/usr/bin/env python3
# running_calories_met.py
# Source: original (written for this reference collection; not collected from an external project)
# Author: ai-agents-complete-reference contributors
# Licence: MIT
# Source URL: none (original work)
# Usage: python3 running_calories_met.py --help
# Safety: local only; no network, no deletion, no external commands, no secrets;
#         print-only, writes nothing.
"""Running calories from MET value, weight and time.

Usage: python3 running_calories_met.py [--help] [options]
Runs with sensible demo defaults when called with no arguments.
Safety: offline, standard library only, print-only; no network, no
deletion, no secrets, and no writing outside stdout.
"""
import argparse


def run(a):
    kcal=a.met*a.weight_kg*(a.minutes/60)
    return f"calories_kcal: {kcal:.0f}\nkcal_per_minute: {kcal/a.minutes:.1f}"


def main():
    p = argparse.ArgumentParser(description='Running calories from MET value, weight and time')
    p.add_argument("--weight-kg", type=float, default=75, help='Weight kg')
    p.add_argument("--minutes", type=float, default=45, help='Minutes running')
    p.add_argument("--met", type=float, default=9.8, help='MET value for the pace')
    a = p.parse_args()
    print(run(a))


if __name__ == "__main__":
    main()
