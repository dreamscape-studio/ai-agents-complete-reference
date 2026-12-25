#!/usr/bin/env python3
# order_cycle_time.py
# Source: original (written for this reference collection; not collected from an external project)
# Author: ai-agents-complete-reference contributors
# Licence: MIT
# Source URL: none (original work)
# Usage: python3 order_cycle_time.py --help
# Safety: local only; no network, no deletion, no external commands, no secrets;
#         print-only, writes nothing.
"""Order-to-delivery cycle time and on-time margin.

Usage: python3 order_cycle_time.py [--help] [options]
Runs with sensible demo defaults when called with no arguments.
Safety: offline, standard library only, print-only; no network, no
deletion, no secrets, and no writing outside stdout.
"""
import argparse


def run(a):
    cycle=a.processing_days+a.transit_days
    return f"cycle_days: {cycle:.1f}\nmargin_to_promise_days: {a.promised_days-cycle:.1f}\non_time: {cycle<=a.promised_days}"


def main():
    p = argparse.ArgumentParser(description='Order-to-delivery cycle time and on-time margin')
    p.add_argument("--processing-days", type=float, default=1.5, help='Processing days')
    p.add_argument("--transit-days", type=float, default=4, help='Transit days')
    p.add_argument("--promised-days", type=float, default=7, help='Promised delivery days')
    a = p.parse_args()
    print(run(a))


if __name__ == "__main__":
    main()
