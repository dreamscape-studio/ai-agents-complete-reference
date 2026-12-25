#!/usr/bin/env python3
# logarithm_change_base.py
# Source: original (written for this reference collection; not collected from an external project)
# Author: ai-agents-complete-reference contributors
# Licence: MIT
# Source URL: none (original work)
# Usage: python3 logarithm_change_base.py --help
# Safety: local only; no network, no deletion, no external commands, no secrets;
#         print-only, writes nothing.
"""Logarithm in any base with change-of-base steps.

Usage: python3 logarithm_change_base.py [--help] [options]
Runs with sensible demo defaults when called with no arguments.
Safety: offline, standard library only, print-only; no network, no
deletion, no secrets, and no writing outside stdout.
"""
import argparse


def run(a):
    import math
    result=math.log(a.value)/math.log(a.base)
    return f"log_base_{a.base:g}_of_{a.value:g}: {result:.6f}\ncheck_base_power: {a.base**result:.2f}"


def main():
    p = argparse.ArgumentParser(description='Logarithm in any base with change-of-base steps')
    p.add_argument("--value", type=float, default=1000, help='Value')
    p.add_argument("--base", type=float, default=2, help='Log base')
    a = p.parse_args()
    print(run(a))


if __name__ == "__main__":
    main()
