#!/usr/bin/env python3
# points_per_game.py
# Source: original (written for this reference collection; not collected from an external project)
# Author: ai-agents-complete-reference contributors
# Licence: MIT
# Source URL: none (original work)
# Usage: python3 points_per_game.py --help
# Safety: local only; no network, no deletion, no external commands, no secrets;
#         print-only, writes nothing.
"""Scoring average and shooting percentages.

Usage: python3 points_per_game.py [--help] [options]
Runs with sensible demo defaults when called with no arguments.
Safety: offline, standard library only, print-only; no network, no
deletion, no secrets, and no writing outside stdout.
"""
import argparse


def run(a):
    return f"points_per_game: {a.points/a.games:.1f}\nfield_goal_percent: {a.made/a.attempts*100:.1f}"


def main():
    p = argparse.ArgumentParser(description='Scoring average and shooting percentages')
    p.add_argument("--points", type=int, default=486, help='Total points')
    p.add_argument("--games", type=int, default=24, help='Games played')
    p.add_argument("--made", type=int, default=180, help='Shots made')
    p.add_argument("--attempts", type=int, default=390, help='Shots attempted')
    a = p.parse_args()
    print(run(a))


if __name__ == "__main__":
    main()
