#!/usr/bin/env python3
# roi_annualized.py
# Source: original (written for this reference collection; not collected from an external project)
# Author: ai-agents-complete-reference contributors
# Licence: MIT
# Source URL: none (original work)
# Usage: python3 roi_annualized.py --help
# Safety: local only; no network, no deletion, no external commands, no secrets;
#         print-only, writes nothing.
"""Total and annualized return on an investment.

Usage: python3 roi_annualized.py [--help] [options]
Runs with sensible demo defaults when called with no arguments.
Safety: offline, standard library only, print-only; no network, no
deletion, no secrets, and no writing outside stdout.
"""
import argparse


def run(a):
    total=(a.final/a.initial-1)*100; cagr=((a.final/a.initial)**(1/a.years)-1)*100
    return f"gain: {a.final-a.initial:.2f}\ntotal_return_percent: {total:.2f}\nannualized_return_percent: {cagr:.2f}"


def main():
    p = argparse.ArgumentParser(description='Total and annualized return on an investment')
    p.add_argument("--initial", type=float, default=10000, help='Initial amount')
    p.add_argument("--final", type=float, default=14500, help='Final amount')
    p.add_argument("--years", type=float, default=3, help='Years held')
    a = p.parse_args()
    print(run(a))


if __name__ == "__main__":
    main()
