#!/usr/bin/env python3
# jetlag_recovery_days.py
# Source: original (written for this reference collection; not collected from an external project)
# Author: ai-agents-complete-reference contributors
# Licence: MIT
# Source URL: none (original work)
# Usage: python3 jetlag_recovery_days.py --help
# Safety: local only; no network, no deletion, no external commands, no secrets;
#         print-only, writes nothing.
"""Rough jet-lag recovery days from time zones crossed.

Usage: python3 jetlag_recovery_days.py [--help] [options]
Runs with sensible demo defaults when called with no arguments.
Safety: offline, standard library only, print-only; no network, no
deletion, no secrets, and no writing outside stdout.
"""
import argparse


def run(a):
    rate=1.0 if a.direction.lower().startswith("e") else 1.5
    days=a.timezones/rate
    return f"timezones_crossed: {a.timezones}\nestimated_recovery_days: {days:.1f}"


def main():
    p = argparse.ArgumentParser(description='Rough jet-lag recovery days from time zones crossed')
    p.add_argument("--timezones", type=float, default=6, help='Time zones crossed')
    p.add_argument("--direction", type=str, default='east', help='east or west')
    a = p.parse_args()
    print(run(a))


if __name__ == "__main__":
    main()
