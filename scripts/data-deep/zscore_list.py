#!/usr/bin/env python3
# zscore_list.py
# Source: original (written for this reference collection; not collected from an external project)
# Author: ai-agents-complete-reference contributors
# Licence: MIT
# Source URL: none (original work)
# Usage: python3 zscore_list.py --help
# Safety: local only; no network, no deletion, no external commands, no secrets;
#         print-only, writes nothing.
"""Z-scores for a list of numbers.

Usage: python3 zscore_list.py [--help] [options]
Runs with sensible demo defaults when called with no arguments.
Safety: offline, standard library only, print-only; no network, no
deletion, no secrets, and no writing outside stdout.
"""
import argparse


def run(a):
    import statistics
    xs=[float(x) for x in a.numbers.split(",")]; mean=statistics.mean(xs); sd=statistics.pstdev(xs)
    zs=[round((x-mean)/sd,2) for x in xs]
    return f"mean: {mean:.2f}\npopulation_sd: {sd:.2f}\nzscores: {zs}"


def main():
    p = argparse.ArgumentParser(description='Z-scores for a list of numbers')
    p.add_argument("--numbers", type=str, default='10,12,14,16,18,30', help='Comma-separated numbers')
    a = p.parse_args()
    print(run(a))


if __name__ == "__main__":
    main()
