#!/usr/bin/env python3
# meeting_cost.py
# Source: original (written for this reference collection; not collected from an external project)
# Author: ai-agents-complete-reference contributors
# Licence: MIT
# Source URL: none (original work)
# Usage: python3 meeting_cost.py --help
# Safety: local only; no network, no deletion, no external commands, no secrets;
#         print-only, writes nothing.
"""Cost of a meeting from attendees and hourly rates.

Usage: python3 meeting_cost.py [--help] [options]
Runs with sensible demo defaults when called with no arguments.
Safety: offline, standard library only, print-only; no network, no
deletion, no secrets, and no writing outside stdout.
"""
import argparse


def run(a):
    cost=a.attendees*a.avg_hourly_rate*a.minutes/60
    return f"cost_per_meeting: {cost:.2f}\ncost_per_month: {cost*a.per_week*4.33:.2f}\ncost_per_year: {cost*a.per_week*52:.2f}\nperson_hours: {a.attendees*a.minutes/60:.1f}"


def main():
    p = argparse.ArgumentParser(description='Cost of a meeting from attendees and hourly rates')
    p.add_argument("--attendees", type=int, default=8, help='Attendees')
    p.add_argument("--avg-hourly-rate", type=float, default=45, help='Average hourly cost')
    p.add_argument("--minutes", type=float, default=60, help='Meeting minutes')
    p.add_argument("--per-week", type=float, default=2, help='Times per week')
    a = p.parse_args()
    print(run(a))


if __name__ == "__main__":
    main()
