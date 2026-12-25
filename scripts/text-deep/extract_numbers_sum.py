#!/usr/bin/env python3
# extract_numbers_sum.py
# Source: original (written for this reference collection; not collected from an external project)
# Author: ai-agents-complete-reference contributors
# Licence: MIT
# Source URL: none (original work)
# Usage: python3 extract_numbers_sum.py --help
# Safety: local only; no network, no deletion, no external commands, no secrets;
#         print-only, writes nothing.
"""Extract numbers from text and summarise them.

Usage: python3 extract_numbers_sum.py [--help] [options]
Runs with sensible demo defaults when called with no arguments.
Safety: offline, standard library only, print-only; no network, no
deletion, no secrets, and no writing outside stdout.
"""
import argparse


def run(a):
    import re
    nums=[float(x) for x in re.findall(r"-?\d+(?:\.\d+)?",a.text)]
    return f"numbers_found: {nums}\ncount: {len(nums)}\nsum: {sum(nums):.2f}\nmean: {sum(nums)/len(nums):.2f}"


def main():
    p = argparse.ArgumentParser(description='Extract numbers from text and summarise them')
    p.add_argument("--text", type=str, default='Paid 12.50 for 3 items, then 7 more and a 2.5 fee', help='Text with numbers')
    a = p.parse_args()
    print(run(a))


if __name__ == "__main__":
    main()
