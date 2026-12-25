#!/usr/bin/env python3
# calorie_deficit_plan.py
# Source: original (written for this reference collection; not collected from an external project)
# Author: ai-agents-complete-reference contributors
# Licence: MIT
# Source URL: none (original work)
# Usage: python3 calorie_deficit_plan.py --help
# Safety: local only; no network, no deletion, no external commands, no secrets;
#         print-only, writes nothing.
"""Weeks to a weight goal at a daily calorie deficit.

Usage: python3 calorie_deficit_plan.py [--help] [options]
Runs with sensible demo defaults when called with no arguments.
Safety: offline, standard library only, print-only; no network, no
deletion, no secrets, and no writing outside stdout.
"""
import argparse


def run(a):
    kg=a.current_kg-a.goal_kg; kcal=kg*7700; days=kcal/a.daily_deficit
    return f"weight_to_lose_kg: {kg:.1f}\ntotal_deficit_kcal: {kcal:.0f}\nestimated_days: {days:.0f}\nestimated_weeks: {days/7:.1f}"


def main():
    p = argparse.ArgumentParser(description='Weeks to a weight goal at a daily calorie deficit')
    p.add_argument("--current-kg", type=float, default=85, help='Current weight kg')
    p.add_argument("--goal-kg", type=float, default=78, help='Goal weight kg')
    p.add_argument("--daily-deficit", type=float, default=500, help='Daily deficit kcal')
    a = p.parse_args()
    print(run(a))


if __name__ == "__main__":
    main()
