#!/usr/bin/env python3
# histogram_bins.py
# Source: original (written for this reference collection; not collected from an external project)
# Author: ai-agents-complete-reference contributors
# Licence: MIT
# Source URL: none (original work)
# Usage: python3 histogram_bins.py --help
# Safety: local only; no network, no deletion, no external commands, no secrets;
#         print-only, writes nothing.
"""Histogram counts for equal-width bins.

Usage: python3 histogram_bins.py [--help] [options]
Runs with sensible demo defaults when called with no arguments.
Safety: offline, standard library only, print-only; no network, no
deletion, no secrets, and no writing outside stdout.
"""
import argparse


def run(a):
    xs=[float(x) for x in a.numbers.split(",")]; lo,hi=min(xs),max(xs); width=(hi-lo)/a.bins
    counts=[0]*a.bins
    for x in xs:
        idx=min(a.bins-1,int((x-lo)/width)); counts[idx]+=1
    lines=[f"bin_{i+1} [{lo+i*width:.1f}-{lo+(i+1)*width:.1f}): {counts[i]} {'#'*counts[i]}" for i in range(a.bins)]
    return "\n".join(lines)


def main():
    p = argparse.ArgumentParser(description='Histogram counts for equal-width bins')
    p.add_argument("--numbers", type=str, default='3,7,8,12,15,18,22,25,27,31', help='Comma-separated numbers')
    p.add_argument("--bins", type=int, default=5, help='Number of bins')
    a = p.parse_args()
    print(run(a))


if __name__ == "__main__":
    main()
