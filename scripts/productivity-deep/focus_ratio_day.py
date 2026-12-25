#!/usr/bin/env python3
# focus_ratio_day.py
# Source: original (written for this reference collection; not collected from an external project)
# Author: ai-agents-complete-reference contributors
# Licence: MIT
# Source URL: none (original work)
# Usage: python3 focus_ratio_day.py --help
# Safety: local only; no network, no deletion, no external commands, no secrets;
#         print-only, writes nothing.
"""Focus ratio of a working day.

Usage: python3 focus_ratio_day.py [--help] [options]
Runs with sensible demo defaults when called with no arguments.
Safety: offline, standard library only, print-only; no network, no
deletion, no secrets, and no writing outside stdout.
"""
import argparse


def run(a):
    total=a.deep_minutes+a.shallow_minutes+a.meeting_minutes
    return f"total_minutes: {total:.0f}\ndeep_percent: {a.deep_minutes/total*100:.0f}\nmeeting_percent: {a.meeting_minutes/total*100:.0f}"


def main():
    p = argparse.ArgumentParser(description='Focus ratio of a working day')
    p.add_argument("--deep-minutes", type=float, default=210, help='Deep work minutes')
    p.add_argument("--shallow-minutes", type=float, default=180, help='Shallow work minutes')
    p.add_argument("--meeting-minutes", type=float, default=90, help='Meeting minutes')
    a = p.parse_args()
    print(run(a))


if __name__ == "__main__":
    main()
