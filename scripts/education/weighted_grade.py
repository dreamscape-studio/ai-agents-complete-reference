#!/usr/bin/env python3
# weighted_grade.py
# Source: original (written for this reference collection; not collected from an external project)
# Author: ai-agents-complete-reference contributors
# Licence: MIT
# Source URL: none (original work)
# Usage: python3 weighted_grade.py --help
# Safety: local only; no network, no deletion, no external commands, no secrets;
#         print-only, writes nothing.
"""Weighted grade from component scores and weights.

Usage: python3 weighted_grade.py [--help] [options]
Runs with sensible demo defaults when called with no arguments.
Safety: offline, standard library only, print-only; no network, no
deletion, no secrets, and no writing outside stdout.
"""
import argparse


def run(a):
    s=[float(x) for x in a.scores.split(",")]; w=[float(x) for x in a.weights.split(",")]
    total=sum(x*y for x,y in zip(s,w))/sum(w)
    return f"components: {len(s)}\nweighted_grade: {total:.2f}"


def main():
    p = argparse.ArgumentParser(description='Weighted grade from component scores and weights')
    p.add_argument("--scores", type=str, default='80,90,75', help='Comma-separated scores')
    p.add_argument("--weights", type=str, default='30,30,40', help='Comma-separated weights')
    a = p.parse_args()
    print(run(a))


if __name__ == "__main__":
    main()
