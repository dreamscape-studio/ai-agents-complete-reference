#!/usr/bin/env python3
# quiz_score_percent.py
# Source: original (written for this reference collection; not collected from an external project)
# Author: ai-agents-complete-reference contributors
# Licence: MIT
# Source URL: none (original work)
# Usage: python3 quiz_score_percent.py --help
# Safety: local only; no network, no deletion, no external commands, no secrets;
#         print-only, writes nothing.
"""Quiz percentage, letter band and points missed.

Usage: python3 quiz_score_percent.py [--help] [options]
Runs with sensible demo defaults when called with no arguments.
Safety: offline, standard library only, print-only; no network, no
deletion, no secrets, and no writing outside stdout.
"""
import argparse


def run(a):
    pct=a.correct/a.total*100
    band="A" if pct>=90 else "B" if pct>=80 else "C" if pct>=70 else "D" if pct>=60 else "F"
    return f"score_percent: {pct:.1f}\nband: {band}\nmissed: {a.total-a.correct}"


def main():
    p = argparse.ArgumentParser(description='Quiz percentage, letter band and points missed')
    p.add_argument("--correct", type=int, default=17, help='Correct answers')
    p.add_argument("--total", type=int, default=20, help='Total questions')
    a = p.parse_args()
    print(run(a))


if __name__ == "__main__":
    main()
