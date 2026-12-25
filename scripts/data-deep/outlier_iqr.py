#!/usr/bin/env python3
# outlier_iqr.py
# Source: original (written for this reference collection; not collected from an external project)
# Author: ai-agents-complete-reference contributors
# Licence: MIT
# Source URL: none (original work)
# Usage: python3 outlier_iqr.py --help
# Safety: local only; no network, no deletion, no external commands, no secrets;
#         print-only, writes nothing.
"""Flag outliers by the interquartile range rule.

Usage: python3 outlier_iqr.py [--help] [options]
Runs with sensible demo defaults when called with no arguments.
Safety: offline, standard library only, print-only; no network, no
deletion, no secrets, and no writing outside stdout.
"""
import argparse


def run(a):
    import statistics
    xs=sorted(float(x) for x in a.numbers.split(","))
    q=statistics.quantiles(xs,n=4); iqr=q[2]-q[0]
    lo,hi=q[0]-1.5*iqr,q[2]+1.5*iqr
    out=[x for x in xs if x<lo or x>hi]
    return f"q1: {q[0]:.2f}\nmedian: {q[1]:.2f}\nq3: {q[2]:.2f}\niqr: {iqr:.2f}\noutliers: {out}"


def main():
    p = argparse.ArgumentParser(description='Flag outliers by the interquartile range rule')
    p.add_argument("--numbers", type=str, default='12,15,14,13,16,15,14,90,13,15', help='Comma-separated numbers')
    a = p.parse_args()
    print(run(a))


if __name__ == "__main__":
    main()
