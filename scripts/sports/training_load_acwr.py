#!/usr/bin/env python3
# training_load_acwr.py
# Source: original (written for this reference collection; not collected from an external project)
# Author: ai-agents-complete-reference contributors
# Licence: MIT
# Source URL: none (original work)
# Usage: python3 training_load_acwr.py --help
# Safety: local only; no network, no deletion, no external commands, no secrets;
#         print-only, writes nothing.
"""Acute to chronic workload ratio.

Usage: python3 training_load_acwr.py [--help] [options]
Runs with sensible demo defaults when called with no arguments.
Safety: offline, standard library only, print-only; no network, no
deletion, no secrets, and no writing outside stdout.
"""
import argparse


def run(a):
    ratio=a.acute_load/a.chronic_load
    band="low" if ratio<0.8 else "optimal" if ratio<=1.3 else "high"
    return f"acwr: {ratio:.2f}\nband: {band}"


def main():
    p = argparse.ArgumentParser(description='Acute to chronic workload ratio')
    p.add_argument("--acute-load", type=float, default=420, help='This week load units')
    p.add_argument("--chronic-load", type=float, default=360, help='Average weekly load units')
    a = p.parse_args()
    print(run(a))


if __name__ == "__main__":
    main()
