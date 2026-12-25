#!/usr/bin/env python3
# credit_hours_load.py
# Source: original (written for this reference collection; not collected from an external project)
# Author: ai-agents-complete-reference contributors
# Licence: MIT
# Source URL: none (original work)
# Usage: python3 credit_hours_load.py --help
# Safety: local only; no network, no deletion, no external commands, no secrets;
#         print-only, writes nothing.
"""Weekly study load implied by credit hours.

Usage: python3 credit_hours_load.py [--help] [options]
Runs with sensible demo defaults when called with no arguments.
Safety: offline, standard library only, print-only; no network, no
deletion, no secrets, and no writing outside stdout.
"""
import argparse


def run(a):
    study=a.credits*a.study_per_credit
    return f"contact_hours_weekly: {a.credits:.0f}\nstudy_hours_weekly: {study:.0f}\ntotal_hours_weekly: {a.credits+study:.0f}"


def main():
    p = argparse.ArgumentParser(description='Weekly study load implied by credit hours')
    p.add_argument("--credits", type=float, default=15, help='Credit hours this term')
    p.add_argument("--study-per-credit", type=float, default=2, help='Study hours per credit weekly')
    a = p.parse_args()
    print(run(a))


if __name__ == "__main__":
    main()
