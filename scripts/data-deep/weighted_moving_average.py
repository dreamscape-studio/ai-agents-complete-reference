#!/usr/bin/env python3
# weighted_moving_average.py
# Source: original (written for this reference collection; not collected from an external project)
# Author: ai-agents-complete-reference contributors
# Licence: MIT
# Source URL: none (original work)
# Usage: python3 weighted_moving_average.py --help
# Safety: local only; no network, no deletion, no external commands, no secrets;
#         print-only, writes nothing.
"""Weighted moving average of the latest values.

Usage: python3 weighted_moving_average.py [--help] [options]
Runs with sensible demo defaults when called with no arguments.
Safety: offline, standard library only, print-only; no network, no
deletion, no secrets, and no writing outside stdout.
"""
import argparse


def run(a):
    xs=[float(x) for x in a.numbers.split(",")]
    out=[]
    for i in range(a.window-1,len(xs)):
        seg=xs[i-a.window+1:i+1]; weights=list(range(1,a.window+1))
        out.append(round(sum(x*w for x,w in zip(seg,weights))/sum(weights),2))
    return f"values: {xs}\nweighted_moving_average_window_{a.window}: {out}"


def main():
    p = argparse.ArgumentParser(description='Weighted moving average of the latest values')
    p.add_argument("--numbers", type=str, default='10,12,11,14,15,17', help='Comma-separated numbers')
    p.add_argument("--window", type=int, default=3, help='Window size')
    a = p.parse_args()
    print(run(a))


if __name__ == "__main__":
    main()
