#!/usr/bin/env python3
# baggage_weight_check.py
# Source: original (written for this reference collection; not collected from an external project)
# Author: ai-agents-complete-reference contributors
# Licence: MIT
# Source URL: none (original work)
# Usage: python3 baggage_weight_check.py --help
# Safety: local only; no network, no deletion, no external commands, no secrets;
#         print-only, writes nothing.
"""Baggage allowance check and excess fee.

Usage: python3 baggage_weight_check.py [--help] [options]
Runs with sensible demo defaults when called with no arguments.
Safety: offline, standard library only, print-only; no network, no
deletion, no secrets, and no writing outside stdout.
"""
import argparse


def run(a):
    excess=max(0.0,a.bag_kg-a.allowance_kg)
    return f"excess_kg: {excess:.1f}\nexcess_fee: {excess*a.fee_per_kg:.2f}\nwithin_allowance: {excess==0}"


def main():
    p = argparse.ArgumentParser(description='Baggage allowance check and excess fee')
    p.add_argument("--bag-kg", type=float, default=26, help='Bag weight kg')
    p.add_argument("--allowance-kg", type=float, default=23, help='Allowance kg')
    p.add_argument("--fee-per-kg", type=float, default=12, help='Excess fee per kg')
    a = p.parse_args()
    print(run(a))


if __name__ == "__main__":
    main()
