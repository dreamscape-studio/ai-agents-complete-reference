#!/usr/bin/env python3
# garden_hose_fill_time.py
# Source: original (written for this reference collection; not collected from an external project)
# Author: ai-agents-complete-reference contributors
# Licence: MIT
# Source URL: none (original work)
# Usage: python3 garden_hose_fill_time.py --help
# Safety: local only; no network, no deletion, no external commands, no secrets;
#         print-only, writes nothing.
"""Time to fill a tank or pool from a hose flow rate.

Usage: python3 garden_hose_fill_time.py [--help] [options]
Runs with sensible demo defaults when called with no arguments.
Safety: offline, standard library only, print-only; no network, no
deletion, no secrets, and no writing outside stdout.
"""
import argparse


def run(a):
    minutes=a.volume_litres/a.flow_litres_per_minute
    return f"fill_minutes: {minutes:.0f}\nfill_hours: {minutes/60:.2f}"


def main():
    p = argparse.ArgumentParser(description='Time to fill a tank or pool from a hose flow rate')
    p.add_argument("--volume-litres", type=float, default=5000, help='Volume to fill litres')
    p.add_argument("--flow-litres-per-minute", type=float, default=18, help='Hose flow litres per minute')
    a = p.parse_args()
    print(run(a))


if __name__ == "__main__":
    main()
