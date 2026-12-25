#!/usr/bin/env python3
# family_budget_per_person.py
# Source: original (written for this reference collection; not collected from an external project)
# Author: ai-agents-complete-reference contributors
# Licence: MIT
# Source URL: none (original work)
# Usage: python3 family_budget_per_person.py --help
# Safety: local only; no network, no deletion, no external commands, no secrets;
#         print-only, writes nothing.
"""Household budget per person and per day.

Usage: python3 family_budget_per_person.py [--help] [options]
Runs with sensible demo defaults when called with no arguments.
Safety: offline, standard library only, print-only; no network, no
deletion, no secrets, and no writing outside stdout.
"""
import argparse


def run(a):
    return f"per_person_monthly: {a.monthly_budget/a.people:.2f}\nper_person_daily: {a.monthly_budget/a.people/30:.2f}\nhousehold_daily: {a.monthly_budget/30:.2f}"


def main():
    p = argparse.ArgumentParser(description='Household budget per person and per day')
    p.add_argument("--monthly-budget", type=float, default=3600, help='Monthly household budget')
    p.add_argument("--people", type=int, default=5, help='People in household')
    a = p.parse_args()
    print(run(a))


if __name__ == "__main__":
    main()
