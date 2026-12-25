#!/usr/bin/env python3
# habit_streak_projection.py
# Source: original (written for this reference collection; not collected from an external project)
# Author: ai-agents-complete-reference contributors
# Licence: MIT
# Source URL: none (original work)
# Usage: python3 habit_streak_projection.py --help
# Safety: local only; no network, no deletion, no external commands, no secrets;
#         print-only, writes nothing.
"""Projected habit completions at an adherence rate.

Usage: python3 habit_streak_projection.py [--help] [options]
Runs with sensible demo defaults when called with no arguments.
Safety: offline, standard library only, print-only; no network, no
deletion, no secrets, and no writing outside stdout.
"""
import argparse


def run(a):
    done=a.days*a.adherence_percent/100
    return f"expected_sessions: {done:.0f}\ntotal_hours: {done*a.minutes_each/60:.1f}\nmissed_days: {a.days-done:.0f}"


def main():
    p = argparse.ArgumentParser(description='Projected habit completions at an adherence rate')
    p.add_argument("--days", type=int, default=90, help='Days in period')
    p.add_argument("--adherence-percent", type=float, default=85, help='Expected adherence percent')
    p.add_argument("--minutes-each", type=float, default=20, help='Minutes per session')
    a = p.parse_args()
    print(run(a))


if __name__ == "__main__":
    main()
