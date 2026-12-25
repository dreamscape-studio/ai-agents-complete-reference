#!/usr/bin/env python3
# factorial_permutations.py
# Source: original (written for this reference collection; not collected from an external project)
# Author: ai-agents-complete-reference contributors
# Licence: MIT
# Source URL: none (original work)
# Usage: python3 factorial_permutations.py --help
# Safety: local only; no network, no deletion, no external commands, no secrets;
#         print-only, writes nothing.
"""Factorial and permutations P(n,r).

Usage: python3 factorial_permutations.py [--help] [options]
Runs with sensible demo defaults when called with no arguments.
Safety: offline, standard library only, print-only; no network, no
deletion, no secrets, and no writing outside stdout.
"""
import argparse


def run(a):
    import math
    return f"factorial_{a.n}: {math.factorial(a.n)}\npermutations_P({a.n},{a.r}): {math.perm(a.n,a.r)}"


def main():
    p = argparse.ArgumentParser(description='Factorial and permutations P(n,r)')
    p.add_argument("--n", type=int, default=10, help='Total items')
    p.add_argument("--r", type=int, default=4, help='Items chosen in order')
    a = p.parse_args()
    print(run(a))


if __name__ == "__main__":
    main()
