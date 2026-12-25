#!/usr/bin/env python3
# rank_percentiles.py
# Source: original (written for this reference collection; not collected from an external project)
# Author: ai-agents-complete-reference contributors
# Licence: MIT
# Source URL: none (original work)
# Usage: python3 rank_percentiles.py --help
# Safety: local only; no network, no deletion, no external commands, no secrets;
#         print-only, writes nothing.
"""Percentile ranks of values within a list.

Usage: python3 rank_percentiles.py [--help] [options]
Runs with sensible demo defaults when called with no arguments.
Safety: offline, standard library only, print-only; no network, no
deletion, no secrets, and no writing outside stdout.
"""
import argparse


def run(a):
    xs=[float(x) for x in a.numbers.split(",")]
    ranks=[round(sum(1 for y in xs if y<x)/len(xs)*100) for x in xs]
    return f"values: {xs}\npercentile_ranks: {ranks}"


def main():
    p = argparse.ArgumentParser(description='Percentile ranks of values within a list')
    p.add_argument("--numbers", type=str, default='55,70,62,88,74,91,67', help='Comma-separated numbers')
    a = p.parse_args()
    print(run(a))


if __name__ == "__main__":
    main()
