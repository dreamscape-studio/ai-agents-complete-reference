#!/usr/bin/env python3
# holiday_gift_budget_split.py
# Source: original (written for this reference collection; not collected from an external project)
# Author: ai-agents-complete-reference contributors
# Licence: MIT
# Source URL: none (original work)
# Usage: python3 holiday_gift_budget_split.py --help
# Safety: local only; no network, no deletion, no external commands, no secrets;
#         print-only, writes nothing.
"""Split a gift budget across recipients by weight.

Usage: python3 holiday_gift_budget_split.py [--help] [options]
Runs with sensible demo defaults when called with no arguments.
Safety: offline, standard library only, print-only; no network, no
deletion, no secrets, and no writing outside stdout.
"""
import argparse


def run(a):
    w=[float(x) for x in a.weights.split(",")]
    shares=[round(a.budget*x/sum(w),2) for x in w]
    return f"recipients: {len(w)}\nshares: {shares}\ntotal_check: {sum(shares):.2f}"


def main():
    p = argparse.ArgumentParser(description='Split a gift budget across recipients by weight')
    p.add_argument("--budget", type=float, default=600, help='Total gift budget')
    p.add_argument("--weights", type=str, default='3,2,2,1,1', help='Recipient weights comma list')
    a = p.parse_args()
    print(run(a))


if __name__ == "__main__":
    main()
