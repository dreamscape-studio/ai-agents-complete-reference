#!/usr/bin/env python3
# shelf_space_allocation.py
# Source: original (written for this reference collection; not collected from an external project)
# Author: ai-agents-complete-reference contributors
# Licence: MIT
# Source URL: none (original work)
# Usage: python3 shelf_space_allocation.py --help
# Safety: local only; no network, no deletion, no external commands, no secrets;
#         print-only, writes nothing.
"""Shelf metres allocated by sales share.

Usage: python3 shelf_space_allocation.py [--help] [options]
Runs with sensible demo defaults when called with no arguments.
Safety: offline, standard library only, print-only; no network, no
deletion, no secrets, and no writing outside stdout.
"""
import argparse


def run(a):
    shares=[float(x) for x in a.shares.split(",")]
    alloc=[round(a.total_shelf_m*s/sum(shares),1) for s in shares]
    return f"categories: {len(shares)}\nallocated_metres: {alloc}\ntotal_allocated: {sum(alloc):.1f}"


def main():
    p = argparse.ArgumentParser(description='Shelf metres allocated by sales share')
    p.add_argument("--total-shelf-m", type=float, default=48, help='Total shelf metres')
    p.add_argument("--shares", type=str, default='40,35,25', help='Category sales share percents')
    a = p.parse_args()
    print(run(a))


if __name__ == "__main__":
    main()
