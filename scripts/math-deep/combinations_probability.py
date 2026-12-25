#!/usr/bin/env python3
# combinations_probability.py
# Source: original (written for this reference collection; not collected from an external project)
# Author: ai-agents-complete-reference contributors
# Licence: MIT
# Source URL: none (original work)
# Usage: python3 combinations_probability.py --help
# Safety: local only; no network, no deletion, no external commands, no secrets;
#         print-only, writes nothing.
"""Combinations C(n,r) and probability of one specific choice.

Usage: python3 combinations_probability.py [--help] [options]
Runs with sensible demo defaults when called with no arguments.
Safety: offline, standard library only, print-only; no network, no
deletion, no secrets, and no writing outside stdout.
"""
import argparse


def run(a):
    import math
    c=math.comb(a.n,a.r)
    return f"combinations_C({a.n},{a.r}): {c}\nprobability_of_one_choice: 1 in {c}\nas_percent: {100/c:.8f}"


def main():
    p = argparse.ArgumentParser(description='Combinations C(n,r) and probability of one specific choice')
    p.add_argument("--n", type=int, default=49, help='Total items')
    p.add_argument("--r", type=int, default=6, help='Items chosen')
    a = p.parse_args()
    print(run(a))


if __name__ == "__main__":
    main()
