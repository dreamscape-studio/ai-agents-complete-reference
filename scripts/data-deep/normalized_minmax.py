#!/usr/bin/env python3
# normalized_minmax.py
# Source: original (written for this reference collection; not collected from an external project)
# Author: ai-agents-complete-reference contributors
# Licence: MIT
# Source URL: none (original work)
# Usage: python3 normalized_minmax.py --help
# Safety: local only; no network, no deletion, no external commands, no secrets;
#         print-only, writes nothing.
"""Min-max normalization of a list to 0-1.

Usage: python3 normalized_minmax.py [--help] [options]
Runs with sensible demo defaults when called with no arguments.
Safety: offline, standard library only, print-only; no network, no
deletion, no secrets, and no writing outside stdout.
"""
import argparse


def run(a):
    xs=[float(x) for x in a.numbers.split(",")]; lo,hi=min(xs),max(xs)
    norm=[round((x-lo)/(hi-lo),3) for x in xs]
    return f"values: {xs}\nmin: {lo}\nmax: {hi}\nnormalized: {norm}"


def main():
    p = argparse.ArgumentParser(description='Min-max normalization of a list to 0-1')
    p.add_argument("--numbers", type=str, default='20,35,50,80,65', help='Comma-separated numbers')
    a = p.parse_args()
    print(run(a))


if __name__ == "__main__":
    main()
