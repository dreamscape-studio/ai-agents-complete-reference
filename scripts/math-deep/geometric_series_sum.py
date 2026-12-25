#!/usr/bin/env python3
# geometric_series_sum.py
# Source: original (written for this reference collection; not collected from an external project)
# Author: ai-agents-complete-reference contributors
# Licence: MIT
# Source URL: none (original work)
# Usage: python3 geometric_series_sum.py --help
# Safety: local only; no network, no deletion, no external commands, no secrets;
#         print-only, writes nothing.
"""Geometric sequence terms and series sum.

Usage: python3 geometric_series_sum.py [--help] [options]
Runs with sensible demo defaults when called with no arguments.
Safety: offline, standard library only, print-only; no network, no
deletion, no secrets, and no writing outside stdout.
"""
import argparse


def run(a):
    seq=[round(a.first*a.ratio**i,3) for i in range(a.terms)]
    total=a.first*(a.ratio**a.terms-1)/(a.ratio-1) if a.ratio!=1 else a.first*a.terms
    return f"sequence: {seq}\nsum_formula: {total:.3f}"


def main():
    p = argparse.ArgumentParser(description='Geometric sequence terms and series sum')
    p.add_argument("--first", type=float, default=2, help='First term')
    p.add_argument("--ratio", type=float, default=1.5, help='Common ratio')
    p.add_argument("--terms", type=int, default=8, help='Number of terms')
    a = p.parse_args()
    print(run(a))


if __name__ == "__main__":
    main()
