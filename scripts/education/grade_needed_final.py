#!/usr/bin/env python3
# grade_needed_final.py
# Source: original (written for this reference collection; not collected from an external project)
# Author: ai-agents-complete-reference contributors
# Licence: MIT
# Source URL: none (original work)
# Usage: python3 grade_needed_final.py --help
# Safety: local only; no network, no deletion, no external commands, no secrets;
#         print-only, writes nothing.
"""Score needed on a final exam to reach a target grade.

Usage: python3 grade_needed_final.py [--help] [options]
Runs with sensible demo defaults when called with no arguments.
Safety: offline, standard library only, print-only; no network, no
deletion, no secrets, and no writing outside stdout.
"""
import argparse


def run(a):
    needed=(a.target_grade-a.current_grade*(1-a.final_weight/100))/(a.final_weight/100)
    return f"needed_on_final_percent: {needed:.1f}\nfeasible: {0<=needed<=100}"


def main():
    p = argparse.ArgumentParser(description='Score needed on a final exam to reach a target grade')
    p.add_argument("--current-grade", type=float, default=82, help='Current grade percent')
    p.add_argument("--final-weight", type=float, default=30, help='Final exam weight percent')
    p.add_argument("--target-grade", type=float, default=85, help='Target overall percent')
    a = p.parse_args()
    print(run(a))


if __name__ == "__main__":
    main()
