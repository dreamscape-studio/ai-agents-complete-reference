#!/usr/bin/env python3
# decision_matrix_score.py
# Source: original (written for this reference collection; not collected from an external project)
# Author: ai-agents-complete-reference contributors
# Licence: MIT
# Source URL: none (original work)
# Usage: python3 decision_matrix_score.py --help
# Safety: local only; no network, no deletion, no external commands, no secrets;
#         print-only, writes nothing.
"""Weighted decision score for one option.

Usage: python3 decision_matrix_score.py [--help] [options]
Runs with sensible demo defaults when called with no arguments.
Safety: offline, standard library only, print-only; no network, no
deletion, no secrets, and no writing outside stdout.
"""
import argparse


def run(a):
    s=[float(x) for x in a.scores.split(",")]; w=[float(x) for x in a.weights.split(",")]
    total=sum(x*y for x,y in zip(s,w))/sum(w)
    return f"criteria: {len(s)}\nweighted_score_out_of_10: {total:.2f}\nstrongest_criterion_index: {s.index(max(s))+1}"


def main():
    p = argparse.ArgumentParser(description='Weighted decision score for one option')
    p.add_argument("--scores", type=str, default='8,6,9,7', help='Criterion scores 1-10')
    p.add_argument("--weights", type=str, default='3,2,4,1', help='Criterion weights')
    a = p.parse_args()
    print(run(a))


if __name__ == "__main__":
    main()
