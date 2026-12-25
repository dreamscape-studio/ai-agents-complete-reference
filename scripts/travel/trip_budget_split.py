#!/usr/bin/env python3
# trip_budget_split.py
# Source: original (written for this reference collection; not collected from an external project)
# Author: ai-agents-complete-reference contributors
# Licence: MIT
# Source URL: none (original work)
# Usage: python3 trip_budget_split.py --help
# Safety: local only; no network, no deletion, no external commands, no secrets;
#         print-only, writes nothing.
"""Split a trip budget across common categories.

Usage: python3 trip_budget_split.py [--help] [options]
Runs with sensible demo defaults when called with no arguments.
Safety: offline, standard library only, print-only; no network, no
deletion, no secrets, and no writing outside stdout.
"""
import argparse


def run(a):
    shares={"lodging":.35,"food":.25,"transport":.20,"activities":.12,"buffer":.08}
    lines=[f"{k}: {a.total_budget*v:.2f}" for k,v in shares.items()]
    lines.append(f"per_day_total: {a.total_budget/a.days:.2f}")
    lines.append(f"per_person_per_day: {a.total_budget/a.days/a.travellers:.2f}")
    return "\n".join(lines)


def main():
    p = argparse.ArgumentParser(description='Split a trip budget across common categories')
    p.add_argument("--total-budget", type=float, default=2400, help='Total trip budget')
    p.add_argument("--days", type=int, default=8, help='Trip days')
    p.add_argument("--travellers", type=int, default=2, help='Travellers')
    a = p.parse_args()
    print(run(a))


if __name__ == "__main__":
    main()
