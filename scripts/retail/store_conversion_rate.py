#!/usr/bin/env python3
# store_conversion_rate.py
# Source: original (written for this reference collection; not collected from an external project)
# Author: ai-agents-complete-reference contributors
# Licence: MIT
# Source URL: none (original work)
# Usage: python3 store_conversion_rate.py --help
# Safety: local only; no network, no deletion, no external commands, no secrets;
#         print-only, writes nothing.
"""Store conversion from footfall to buyers.

Usage: python3 store_conversion_rate.py [--help] [options]
Runs with sensible demo defaults when called with no arguments.
Safety: offline, standard library only, print-only; no network, no
deletion, no secrets, and no writing outside stdout.
"""
import argparse


def run(a):
    return f"conversion_percent: {a.buyers/a.visitors*100:.1f}\nnon_buyers: {a.visitors-a.buyers}"


def main():
    p = argparse.ArgumentParser(description='Store conversion from footfall to buyers')
    p.add_argument("--visitors", type=int, default=8400, help='Store visitors')
    p.add_argument("--buyers", type=int, default=2268, help='Buyers')
    a = p.parse_args()
    print(run(a))


if __name__ == "__main__":
    main()
