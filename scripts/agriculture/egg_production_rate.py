#!/usr/bin/env python3
# egg_production_rate.py
# Source: original (written for this reference collection; not collected from an external project)
# Author: ai-agents-complete-reference contributors
# Licence: MIT
# Source URL: none (original work)
# Usage: python3 egg_production_rate.py --help
# Safety: local only; no network, no deletion, no external commands, no secrets;
#         print-only, writes nothing.
"""Laying rate and eggs per hen per year.

Usage: python3 egg_production_rate.py [--help] [options]
Runs with sensible demo defaults when called with no arguments.
Safety: offline, standard library only, print-only; no network, no
deletion, no secrets, and no writing outside stdout.
"""
import argparse


def run(a):
    rate=a.eggs_per_day/a.hens*100
    return f"laying_rate_percent: {rate:.1f}\neggs_per_hen_year: {rate/100*365:.0f}\ndozens_per_day: {a.eggs_per_day/12:.1f}"


def main():
    p = argparse.ArgumentParser(description='Laying rate and eggs per hen per year')
    p.add_argument("--hens", type=int, default=500, help='Laying hens')
    p.add_argument("--eggs-per-day", type=float, default=420, help='Eggs collected per day')
    a = p.parse_args()
    print(run(a))


if __name__ == "__main__":
    main()
