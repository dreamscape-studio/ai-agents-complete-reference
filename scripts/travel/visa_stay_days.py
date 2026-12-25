#!/usr/bin/env python3
# visa_stay_days.py
# Source: original (written for this reference collection; not collected from an external project)
# Author: ai-agents-complete-reference contributors
# Licence: MIT
# Source URL: none (original work)
# Usage: python3 visa_stay_days.py --help
# Safety: local only; no network, no deletion, no external commands, no secrets;
#         print-only, writes nothing.
"""Remaining permitted stay days.

Usage: python3 visa_stay_days.py [--help] [options]
Runs with sensible demo defaults when called with no arguments.
Safety: offline, standard library only, print-only; no network, no
deletion, no secrets, and no writing outside stdout.
"""
import argparse


def run(a):
    left=a.limit_days-a.days_used
    return f"days_remaining: {left}\npercent_used: {a.days_used/a.limit_days*100:.1f}\noverstay: {left<0}"


def main():
    p = argparse.ArgumentParser(description='Remaining permitted stay days')
    p.add_argument("--limit-days", type=int, default=90, help='Permitted stay days')
    p.add_argument("--days-used", type=int, default=37, help='Days already used')
    a = p.parse_args()
    print(run(a))


if __name__ == "__main__":
    main()
