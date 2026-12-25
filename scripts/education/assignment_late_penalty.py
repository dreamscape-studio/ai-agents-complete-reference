#!/usr/bin/env python3
# assignment_late_penalty.py
# Source: original (written for this reference collection; not collected from an external project)
# Author: ai-agents-complete-reference contributors
# Licence: MIT
# Source URL: none (original work)
# Usage: python3 assignment_late_penalty.py --help
# Safety: local only; no network, no deletion, no external commands, no secrets;
#         print-only, writes nothing.
"""Grade after a per-day late penalty.

Usage: python3 assignment_late_penalty.py [--help] [options]
Runs with sensible demo defaults when called with no arguments.
Safety: offline, standard library only, print-only; no network, no
deletion, no secrets, and no writing outside stdout.
"""
import argparse


def run(a):
    final=max(0.0,a.raw_score-a.days_late*a.penalty_per_day)
    return f"penalty_points: {a.days_late*a.penalty_per_day:.0f}\nfinal_score: {final:.0f}"


def main():
    p = argparse.ArgumentParser(description='Grade after a per-day late penalty')
    p.add_argument("--raw-score", type=float, default=88, help='Score before penalty')
    p.add_argument("--days-late", type=int, default=3, help='Days late')
    p.add_argument("--penalty-per-day", type=float, default=5, help='Penalty points per day')
    a = p.parse_args()
    print(run(a))


if __name__ == "__main__":
    main()
