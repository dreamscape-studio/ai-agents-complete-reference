#!/usr/bin/env python3
# pomodoro_cycles_day.py
# Source: original (written for this reference collection; not collected from an external project)
# Author: ai-agents-complete-reference contributors
# Licence: MIT
# Source URL: none (original work)
# Usage: python3 pomodoro_cycles_day.py --help
# Safety: local only; no network, no deletion, no external commands, no secrets;
#         print-only, writes nothing.
"""Pomodoro cycles and breaks in a work session.

Usage: python3 pomodoro_cycles_day.py [--help] [options]
Runs with sensible demo defaults when called with no arguments.
Safety: offline, standard library only, print-only; no network, no
deletion, no secrets, and no writing outside stdout.
"""
import argparse


def run(a):
    import math
    cycles=math.floor(a.session_hours*60/(a.focus_minutes+a.break_minutes))
    return f"cycles: {cycles}\nfocus_minutes_total: {cycles*a.focus_minutes:.0f}\nbreak_minutes_total: {cycles*a.break_minutes:.0f}\nlong_breaks_every_4: {cycles//4}"


def main():
    p = argparse.ArgumentParser(description='Pomodoro cycles and breaks in a work session')
    p.add_argument("--session-hours", type=float, default=4, help='Session hours')
    p.add_argument("--focus-minutes", type=float, default=25, help='Focus minutes')
    p.add_argument("--break-minutes", type=float, default=5, help='Break minutes')
    a = p.parse_args()
    print(run(a))


if __name__ == "__main__":
    main()
