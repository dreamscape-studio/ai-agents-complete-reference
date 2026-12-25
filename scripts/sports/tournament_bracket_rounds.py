#!/usr/bin/env python3
# tournament_bracket_rounds.py
# Source: original (written for this reference collection; not collected from an external project)
# Author: ai-agents-complete-reference contributors
# Licence: MIT
# Source URL: none (original work)
# Usage: python3 tournament_bracket_rounds.py --help
# Safety: local only; no network, no deletion, no external commands, no secrets;
#         print-only, writes nothing.
"""Rounds and byes for a single-elimination bracket.

Usage: python3 tournament_bracket_rounds.py [--help] [options]
Runs with sensible demo defaults when called with no arguments.
Safety: offline, standard library only, print-only; no network, no
deletion, no secrets, and no writing outside stdout.
"""
import argparse


def run(a):
    import math
    rounds=math.ceil(math.log2(a.players)); slots=2**rounds
    return f"rounds_needed: {rounds}\nbracket_slots: {slots}\nbyes: {slots-a.players}\nmatches_total: {a.players-1}"


def main():
    p = argparse.ArgumentParser(description='Rounds and byes for a single-elimination bracket')
    p.add_argument("--players", type=int, default=24, help='Players entered')
    a = p.parse_args()
    print(run(a))


if __name__ == "__main__":
    main()
