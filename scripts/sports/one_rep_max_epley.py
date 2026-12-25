#!/usr/bin/env python3
# one_rep_max_epley.py
# Source: original (written for this reference collection; not collected from an external project)
# Author: ai-agents-complete-reference contributors
# Licence: MIT
# Source URL: none (original work)
# Usage: python3 one_rep_max_epley.py --help
# Safety: local only; no network, no deletion, no external commands, no secrets;
#         print-only, writes nothing.
"""One-rep max estimate by the Epley formula.

Usage: python3 one_rep_max_epley.py [--help] [options]
Runs with sensible demo defaults when called with no arguments.
Safety: offline, standard library only, print-only; no network, no
deletion, no secrets, and no writing outside stdout.
"""
import argparse


def run(a):
    orm=a.weight_kg*(1+a.reps/30)
    return f"one_rep_max_kg: {orm:.1f}\nworking_80_percent_kg: {orm*0.8:.1f}\nworking_70_percent_kg: {orm*0.7:.1f}"


def main():
    p = argparse.ArgumentParser(description='One-rep max estimate by the Epley formula')
    p.add_argument("--weight-kg", type=float, default=100, help='Weight lifted kg')
    p.add_argument("--reps", type=int, default=6, help='Repetitions completed')
    a = p.parse_args()
    print(run(a))


if __name__ == "__main__":
    main()
