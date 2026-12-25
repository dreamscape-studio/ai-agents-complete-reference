#!/usr/bin/env python3
# pearson_from_lists.py
# Source: original (written for this reference collection; not collected from an external project)
# Author: ai-agents-complete-reference contributors
# Licence: MIT
# Source URL: none (original work)
# Usage: python3 pearson_from_lists.py --help
# Safety: local only; no network, no deletion, no external commands, no secrets;
#         print-only, writes nothing.
"""Pearson correlation between two equal lists.

Usage: python3 pearson_from_lists.py [--help] [options]
Runs with sensible demo defaults when called with no arguments.
Safety: offline, standard library only, print-only; no network, no
deletion, no secrets, and no writing outside stdout.
"""
import argparse


def run(a):
    import math,statistics
    xs=[float(v) for v in a.x.split(",")]; ys=[float(v) for v in a.y.split(",")]
    mx,my=statistics.mean(xs),statistics.mean(ys)
    num=sum((p-mx)*(q-my) for p,q in zip(xs,ys))
    den=math.sqrt(sum((p-mx)**2 for p in xs)*sum((q-my)**2 for q in ys))
    return f"pairs: {len(xs)}\npearson_r: {num/den:.3f}\nr_squared: {(num/den)**2:.3f}"


def main():
    p = argparse.ArgumentParser(description='Pearson correlation between two equal lists')
    p.add_argument("--x", type=str, default='1,2,3,4,5,6', help='First list')
    p.add_argument("--y", type=str, default='2,4,5,4,6,8', help='Second list')
    a = p.parse_args()
    print(run(a))


if __name__ == "__main__":
    main()
