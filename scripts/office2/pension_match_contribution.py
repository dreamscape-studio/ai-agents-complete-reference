#!/usr/bin/env python3
"""Employee pension contribution with employer match cap

Usage: python3 pension_match_contribution.py [--help] [options]
Runs with sensible demo defaults when called with no arguments.
Source: original
Licence: MIT
Safety: offline, standard library only, print-only; no network, no
deletion, no secrets, and no writing outside stdout.
"""
import argparse
import math
import re
import statistics
from collections import Counter
from datetime import date, timedelta


def run(a):
    emp=a.salary*a.employee_percent/100
    employer=min(emp*a.match_percent/100,a.salary*a.match_cap_percent/100)
    return f"employee/year: {emp:.2f}\nemployer match/year: {employer:.2f}\ntotal/year: {emp+employer:.2f}\nmonthly total: {(emp+employer)/12:.2f}" 


def main():
    p = argparse.ArgumentParser(description='Employee pension contribution with employer match cap')
    p.add_argument("--salary", type=float, default=60000.0, help='Annual salary')
    p.add_argument("--employee-percent", type=float, default=6.0, help='Employee contribution percent')
    p.add_argument("--match-percent", type=float, default=50.0, help='Employer matches this percent of employee contribution')
    p.add_argument("--match-cap-percent", type=float, default=3.0, help='Match cap as percent of salary')
    a = p.parse_args()
    print(run(a))


if __name__ == "__main__":
    main()
