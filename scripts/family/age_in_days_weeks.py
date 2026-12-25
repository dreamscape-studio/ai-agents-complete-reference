#!/usr/bin/env python3
# age_in_days_weeks.py
# Source: original (written for this reference collection; not collected from an external project)
# Author: ai-agents-complete-reference contributors
# Licence: MIT
# Source URL: none (original work)
# Usage: python3 age_in_days_weeks.py --help
# Safety: local only; no network, no deletion, no external commands, no secrets;
#         print-only, writes nothing.
"""Age expressed in days, weeks and months.

Usage: python3 age_in_days_weeks.py [--help] [options]
Runs with sensible demo defaults when called with no arguments.
Safety: offline, standard library only, print-only; no network, no
deletion, no secrets, and no writing outside stdout.
"""
import argparse


def run(a):
    days=a.age_years*365.25
    return f"age_days: {days:.0f}\nage_weeks: {days/7:.0f}\nage_months: {a.age_years*12:.0f}\ndays_to_next_birthday_approx: {365.25-(days%365.25):.0f}"


def main():
    p = argparse.ArgumentParser(description='Age expressed in days, weeks and months')
    p.add_argument("--age-years", type=float, default=9.5, help='Age in years, decimal')
    a = p.parse_args()
    print(run(a))


if __name__ == "__main__":
    main()
