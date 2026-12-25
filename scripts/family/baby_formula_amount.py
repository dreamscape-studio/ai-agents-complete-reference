#!/usr/bin/env python3
# baby_formula_amount.py
# Source: original (written for this reference collection; not collected from an external project)
# Author: ai-agents-complete-reference contributors
# Licence: MIT
# Source URL: none (original work)
# Usage: python3 baby_formula_amount.py --help
# Safety: local only; no network, no deletion, no external commands, no secrets;
#         print-only, writes nothing.
"""Formula scoops and water for a day of feeds.

Usage: python3 baby_formula_amount.py [--help] [options]
Runs with sensible demo defaults when called with no arguments.
Safety: offline, standard library only, print-only; no network, no
deletion, no secrets, and no writing outside stdout.
"""
import argparse


def run(a):
    total_ml=a.feeds_per_day*a.ml_per_feed; scoops=total_ml/30*a.scoops_per_30ml
    return f"total_ml_per_day: {total_ml:.0f}\nscoops_per_day: {scoops:.0f}\nscoops_per_feed: {scoops/a.feeds_per_day:.1f}"


def main():
    p = argparse.ArgumentParser(description='Formula scoops and water for a day of feeds')
    p.add_argument("--feeds-per-day", type=int, default=6, help='Feeds per day')
    p.add_argument("--ml-per-feed", type=float, default=150, help='Millilitres per feed')
    p.add_argument("--scoops-per-30ml", type=float, default=1, help='Scoops per 30 ml')
    a = p.parse_args()
    print(run(a))


if __name__ == "__main__":
    main()
