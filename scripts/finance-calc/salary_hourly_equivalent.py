#!/usr/bin/env python3
# salary_hourly_equivalent.py
# Source: original (written for this reference collection; not collected from an external project)
# Author: ai-agents-complete-reference contributors
# Licence: MIT
# Source URL: none (original work)
# Usage: python3 salary_hourly_equivalent.py --help
# Safety: local only; no network, no deletion, no external commands, no secrets;
#         print-only, writes nothing.
"""Hourly, daily and monthly equivalents of an annual salary.

Usage: python3 salary_hourly_equivalent.py [--help] [options]
Runs with sensible demo defaults when called with no arguments.
Safety: offline, standard library only, print-only; no network, no
deletion, no secrets, and no writing outside stdout.
"""
import argparse


def run(a):
    hours=a.hours_per_week*a.weeks_per_year
    return f"hourly_rate: {a.annual_salary/hours:.2f}\ndaily_rate_8h: {a.annual_salary/hours*8:.2f}\nmonthly_salary: {a.annual_salary/12:.2f}\nweekly_salary: {a.annual_salary/a.weeks_per_year:.2f}"


def main():
    p = argparse.ArgumentParser(description='Hourly, daily and monthly equivalents of an annual salary')
    p.add_argument("--annual-salary", type=float, default=60000, help='Annual salary')
    p.add_argument("--hours-per-week", type=float, default=40, help='Working hours per week')
    p.add_argument("--weeks-per-year", type=float, default=52, help='Working weeks per year')
    a = p.parse_args()
    print(run(a))


if __name__ == "__main__":
    main()
