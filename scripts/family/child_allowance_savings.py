#!/usr/bin/env python3
# child_allowance_savings.py
# Source: original (written for this reference collection; not collected from an external project)
# Author: ai-agents-complete-reference contributors
# Licence: MIT
# Source URL: none (original work)
# Usage: python3 child_allowance_savings.py --help
# Safety: local only; no network, no deletion, no external commands, no secrets;
#         print-only, writes nothing.
"""Child allowance saved over a year with a savings share.

Usage: python3 child_allowance_savings.py [--help] [options]
Runs with sensible demo defaults when called with no arguments.
Safety: offline, standard library only, print-only; no network, no
deletion, no secrets, and no writing outside stdout.
"""
import argparse


def run(a):
    saved=a.weekly_allowance*a.save_percent/100*a.weeks
    return f"total_allowance: {a.weekly_allowance*a.weeks:.2f}\nsaved: {saved:.2f}\nspending_money: {a.weekly_allowance*a.weeks-saved:.2f}"


def main():
    p = argparse.ArgumentParser(description='Child allowance saved over a year with a savings share')
    p.add_argument("--weekly-allowance", type=float, default=10, help='Weekly allowance')
    p.add_argument("--save-percent", type=float, default=40, help='Percent saved')
    p.add_argument("--weeks", type=int, default=52, help='Weeks')
    a = p.parse_args()
    print(run(a))


if __name__ == "__main__":
    main()
