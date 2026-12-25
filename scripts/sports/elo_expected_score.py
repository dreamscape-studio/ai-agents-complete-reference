#!/usr/bin/env python3
# elo_expected_score.py
# Source: original (written for this reference collection; not collected from an external project)
# Author: ai-agents-complete-reference contributors
# Licence: MIT
# Source URL: none (original work)
# Usage: python3 elo_expected_score.py --help
# Safety: local only; no network, no deletion, no external commands, no secrets;
#         print-only, writes nothing.
"""Elo expected score and rating change.

Usage: python3 elo_expected_score.py [--help] [options]
Runs with sensible demo defaults when called with no arguments.
Safety: offline, standard library only, print-only; no network, no
deletion, no secrets, and no writing outside stdout.
"""
import argparse


def run(a):
    exp=1/(1+10**((a.opponent-a.rating)/400))
    return f"expected_score: {exp:.3f}\nwin_probability_percent: {exp*100:.1f}\nrating_gain_if_win: {a.k*(1-exp):.1f}\nrating_loss_if_lose: {-a.k*exp:.1f}"


def main():
    p = argparse.ArgumentParser(description='Elo expected score and rating change')
    p.add_argument("--rating", type=float, default=1650, help='Your rating')
    p.add_argument("--opponent", type=float, default=1720, help='Opponent rating')
    p.add_argument("--k", type=float, default=32, help='K factor')
    a = p.parse_args()
    print(run(a))


if __name__ == "__main__":
    main()
