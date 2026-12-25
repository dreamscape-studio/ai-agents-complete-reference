#!/usr/bin/env python3
# delegation_time_roi.py
# Source: original (written for this reference collection; not collected from an external project)
# Author: ai-agents-complete-reference contributors
# Licence: MIT
# Source URL: none (original work)
# Usage: python3 delegation_time_roi.py --help
# Safety: local only; no network, no deletion, no external commands, no secrets;
#         print-only, writes nothing.
"""Whether delegating a recurring task pays back.

Usage: python3 delegation_time_roi.py [--help] [options]
Runs with sensible demo defaults when called with no arguments.
Safety: offline, standard library only, print-only; no network, no
deletion, no secrets, and no writing outside stdout.
"""
import argparse


def run(a):
    saved=a.minutes_per_week/60*a.weeks; net=saved-a.training_hours
    return f"hours_saved_over_period: {saved:.1f}\nnet_after_training: {net:.1f}\npayback_weeks: {a.training_hours/(a.minutes_per_week/60):.1f}"


def main():
    p = argparse.ArgumentParser(description='Whether delegating a recurring task pays back')
    p.add_argument("--minutes-per-week", type=float, default=90, help='Minutes the task takes weekly')
    p.add_argument("--training-hours", type=float, default=3, help='Hours to train someone')
    p.add_argument("--weeks", type=int, default=26, help='Weeks considered')
    a = p.parse_args()
    print(run(a))


if __name__ == "__main__":
    main()
