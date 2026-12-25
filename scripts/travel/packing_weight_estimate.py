#!/usr/bin/env python3
# packing_weight_estimate.py
# Source: original (written for this reference collection; not collected from an external project)
# Author: ai-agents-complete-reference contributors
# Licence: MIT
# Source URL: none (original work)
# Usage: python3 packing_weight_estimate.py --help
# Safety: local only; no network, no deletion, no external commands, no secrets;
#         print-only, writes nothing.
"""Estimated packed weight from item counts.

Usage: python3 packing_weight_estimate.py [--help] [options]
Runs with sensible demo defaults when called with no arguments.
Safety: offline, standard library only, print-only; no network, no
deletion, no secrets, and no writing outside stdout.
"""
import argparse


def run(a):
    total=a.clothes_kg+a.shoes_kg+a.toiletries_kg+a.electronics_kg+a.bag_kg
    return f"total_packed_kg: {total:.1f}\nheaviest_category_kg: {max(a.clothes_kg,a.shoes_kg,a.toiletries_kg,a.electronics_kg,a.bag_kg):.1f}"


def main():
    p = argparse.ArgumentParser(description='Estimated packed weight from item counts')
    p.add_argument("--clothes-kg", type=float, default=6, help='Clothes kg')
    p.add_argument("--shoes-kg", type=float, default=1.6, help='Shoes kg')
    p.add_argument("--toiletries-kg", type=float, default=1.2, help='Toiletries kg')
    p.add_argument("--electronics-kg", type=float, default=2.4, help='Electronics kg')
    p.add_argument("--bag-kg", type=float, default=3.5, help='Empty bag kg')
    a = p.parse_args()
    print(run(a))


if __name__ == "__main__":
    main()
