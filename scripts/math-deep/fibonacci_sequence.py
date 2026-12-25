#!/usr/bin/env python3
# fibonacci_sequence.py
# Source: original (written for this reference collection; not collected from an external project)
# Author: ai-agents-complete-reference contributors
# Licence: MIT
# Source URL: none (original work)
# Usage: python3 fibonacci_sequence.py --help
# Safety: local only; no network, no deletion, no external commands, no secrets;
#         print-only, writes nothing.
"""Fibonacci numbers and golden-ratio approximations.

Usage: python3 fibonacci_sequence.py [--help] [options]
Runs with sensible demo defaults when called with no arguments.
Safety: offline, standard library only, print-only; no network, no
deletion, no secrets, and no writing outside stdout.
"""
import argparse


def run(a):
    seq=[0,1]
    while len(seq)<a.count: seq.append(seq[-1]+seq[-2])
    seq=seq[:a.count]
    ratio=seq[-1]/seq[-2] if len(seq)>2 and seq[-2] else 0
    return f"sequence: {seq}\nlast_ratio: {ratio:.6f}\nsum: {sum(seq)}"


def main():
    p = argparse.ArgumentParser(description='Fibonacci numbers and golden-ratio approximations')
    p.add_argument("--count", type=int, default=15, help='How many terms')
    a = p.parse_args()
    print(run(a))


if __name__ == "__main__":
    main()
