#!/usr/bin/env python3
# class_rank_percentile.py
# Source: original (written for this reference collection; not collected from an external project)
# Author: ai-agents-complete-reference contributors
# Licence: MIT
# Source URL: none (original work)
# Usage: python3 class_rank_percentile.py --help
# Safety: local only; no network, no deletion, no external commands, no secrets;
#         print-only, writes nothing.
"""Percentile from class rank and class size.

Usage: python3 class_rank_percentile.py [--help] [options]
Runs with sensible demo defaults when called with no arguments.
Safety: offline, standard library only, print-only; no network, no
deletion, no secrets, and no writing outside stdout.
"""
import argparse


def run(a):
    pct=(a.class_size-a.rank)/(a.class_size-1)*100
    return f"percentile: {pct:.1f}\ntop_percent: {a.rank/a.class_size*100:.1f}\nstudents_below: {a.class_size-a.rank}"


def main():
    p = argparse.ArgumentParser(description='Percentile from class rank and class size')
    p.add_argument("--rank", type=int, default=12, help='Rank, 1 is top')
    p.add_argument("--class-size", type=int, default=180, help='Students in class')
    a = p.parse_args()
    print(run(a))


if __name__ == "__main__":
    main()
