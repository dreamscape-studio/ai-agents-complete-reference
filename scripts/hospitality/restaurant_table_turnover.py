#!/usr/bin/env python3
# restaurant_table_turnover.py
# Source: original (written for this reference collection; not collected from an external project)
# Author: ai-agents-complete-reference contributors
# Licence: MIT
# Source URL: none (original work)
# Usage: python3 restaurant_table_turnover.py --help
# Safety: local only; no network, no deletion, no external commands, no secrets;
#         print-only, writes nothing.
"""Table turns and covers per service.

Usage: python3 restaurant_table_turnover.py [--help] [options]
Runs with sensible demo defaults when called with no arguments.
Safety: offline, standard library only, print-only; no network, no
deletion, no secrets, and no writing outside stdout.
"""
import argparse


def run(a):
    turns=a.service_hours*60/a.meal_minutes; covers=a.tables*a.seats_per_table*turns
    return f"turns_per_table: {turns:.2f}\nestimated_covers: {covers:.0f}"


def main():
    p = argparse.ArgumentParser(description='Table turns and covers per service')
    p.add_argument("--tables", type=int, default=28, help='Tables')
    p.add_argument("--seats-per-table", type=float, default=3.2, help='Average seats per table')
    p.add_argument("--service-hours", type=float, default=4, help='Service hours')
    p.add_argument("--meal-minutes", type=float, default=75, help='Average meal minutes')
    a = p.parse_args()
    print(run(a))


if __name__ == "__main__":
    main()
