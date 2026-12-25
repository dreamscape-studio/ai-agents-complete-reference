#!/usr/bin/env python3
# screen_time_weekly.py
# Source: original (written for this reference collection; not collected from an external project)
# Author: ai-agents-complete-reference contributors
# Licence: MIT
# Source URL: none (original work)
# Usage: python3 screen_time_weekly.py --help
# Safety: local only; no network, no deletion, no external commands, no secrets;
#         print-only, writes nothing.
"""Weekly screen time against a daily guideline.

Usage: python3 screen_time_weekly.py [--help] [options]
Runs with sensible demo defaults when called with no arguments.
Safety: offline, standard library only, print-only; no network, no
deletion, no secrets, and no writing outside stdout.
"""
import argparse


def run(a):
    weekly=a.hours_per_day*7; over=max(0.0,(a.hours_per_day-a.guideline_hours)*7)
    return f"weekly_hours: {weekly:.1f}\nhours_over_guideline_weekly: {over:.1f}\ndays_worth_per_year: {weekly*52/24:.0f}"


def main():
    p = argparse.ArgumentParser(description='Weekly screen time against a daily guideline')
    p.add_argument("--hours-per-day", type=float, default=2.5, help='Screen hours per day')
    p.add_argument("--guideline-hours", type=float, default=2, help='Guideline hours per day')
    a = p.parse_args()
    print(run(a))


if __name__ == "__main__":
    main()
