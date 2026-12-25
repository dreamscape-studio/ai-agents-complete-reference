#!/usr/bin/env python3
# mode_median_range.py
# Source: original (written for this reference collection; not collected from an external project)
# Author: ai-agents-complete-reference contributors
# Licence: MIT
# Source URL: none (original work)
# Usage: python3 mode_median_range.py --help
# Safety: local only; no network, no deletion, no external commands, no secrets;
#         print-only, writes nothing.
"""Mode, median, range and midrange of a list.

Usage: python3 mode_median_range.py [--help] [options]
Runs with sensible demo defaults when called with no arguments.
Safety: offline, standard library only, print-only; no network, no
deletion, no secrets, and no writing outside stdout.
"""
import argparse


def run(a):
    import statistics
    xs=[float(x) for x in a.numbers.split(",")]
    return f"count: {len(xs)}\nmode: {statistics.mode(xs)}\nmedian: {statistics.median(xs)}\nrange: {max(xs)-min(xs)}\nmidrange: {(max(xs)+min(xs))/2}"


def main():
    p = argparse.ArgumentParser(description='Mode, median, range and midrange of a list')
    p.add_argument("--numbers", type=str, default='4,7,7,9,12,7,15,9', help='Comma-separated numbers')
    a = p.parse_args()
    print(run(a))


if __name__ == "__main__":
    main()
