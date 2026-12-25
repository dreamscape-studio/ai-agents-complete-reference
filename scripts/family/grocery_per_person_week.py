#!/usr/bin/env python3
# grocery_per_person_week.py
# Source: original (written for this reference collection; not collected from an external project)
# Author: ai-agents-complete-reference contributors
# Licence: MIT
# Source URL: none (original work)
# Usage: python3 grocery_per_person_week.py --help
# Safety: local only; no network, no deletion, no external commands, no secrets;
#         print-only, writes nothing.
"""Grocery spend per person per week.

Usage: python3 grocery_per_person_week.py [--help] [options]
Runs with sensible demo defaults when called with no arguments.
Safety: offline, standard library only, print-only; no network, no
deletion, no secrets, and no writing outside stdout.
"""
import argparse


def run(a):
    per_person=a.weekly_spend/a.people
    return f"per_person_weekly: {per_person:.2f}\nper_person_meal: {per_person/a.meals_at_home:.2f}\nannual_spend: {a.weekly_spend*52:.2f}"


def main():
    p = argparse.ArgumentParser(description='Grocery spend per person per week')
    p.add_argument("--weekly-spend", type=float, default=210, help='Weekly grocery spend')
    p.add_argument("--people", type=int, default=5, help='People fed')
    p.add_argument("--meals-at-home", type=int, default=18, help='Meals at home per person weekly')
    a = p.parse_args()
    print(run(a))


if __name__ == "__main__":
    main()
