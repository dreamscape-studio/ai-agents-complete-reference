#!/usr/bin/env python3
# down_payment_savings.py
# Source: original (written for this reference collection; not collected from an external project)
# Author: ai-agents-complete-reference contributors
# Licence: MIT
# Source URL: none (original work)
# Usage: python3 down_payment_savings.py --help
# Safety: local only; no network, no deletion, no external commands, no secrets;
#         print-only, writes nothing.
"""Down payment target and monthly saving to reach it.

Usage: python3 down_payment_savings.py [--help] [options]
Runs with sensible demo defaults when called with no arguments.
Safety: offline, standard library only, print-only; no network, no
deletion, no secrets, and no writing outside stdout.
"""
import argparse


def run(a):
    target=a.price*a.down_percent/100; gap=max(0.0,target-a.saved)
    return f"down_payment_target: {target:.2f}\nremaining_gap: {gap:.2f}\nmonthly_saving_needed: {gap/a.months:.2f}"


def main():
    p = argparse.ArgumentParser(description='Down payment target and monthly saving to reach it')
    p.add_argument("--price", type=float, default=340000, help='Property price')
    p.add_argument("--down-percent", type=float, default=20, help='Down payment percent')
    p.add_argument("--saved", type=float, default=22000, help='Already saved')
    p.add_argument("--months", type=int, default=30, help='Months to save')
    a = p.parse_args()
    print(run(a))


if __name__ == "__main__":
    main()
