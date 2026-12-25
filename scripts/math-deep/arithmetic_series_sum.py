#!/usr/bin/env python3
# arithmetic_series_sum.py
# Source: original (written for this reference collection; not collected from an external project)
# Author: ai-agents-complete-reference contributors
# Licence: MIT
# Source URL: none (original work)
# Usage: python3 arithmetic_series_sum.py --help
# Safety: local only; no network, no deletion, no external commands, no secrets;
#         print-only, writes nothing.
"""Arithmetic sequence terms and series sum.

Usage: python3 arithmetic_series_sum.py [--help] [options]
Runs with sensible demo defaults when called with no arguments.
Safety: offline, standard library only, print-only; no network, no
deletion, no secrets, and no writing outside stdout.
"""
import argparse


def run(a):
    seq=[a.first+i*a.difference for i in range(a.terms)]
    return f"sequence: {seq}\nlast_term: {seq[-1]}\nsum: {sum(seq)}"


def main():
    p = argparse.ArgumentParser(description='Arithmetic sequence terms and series sum')
    p.add_argument("--first", type=float, default=3, help='First term')
    p.add_argument("--difference", type=float, default=4, help='Common difference')
    p.add_argument("--terms", type=int, default=12, help='Number of terms')
    a = p.parse_args()
    print(run(a))


if __name__ == "__main__":
    main()
