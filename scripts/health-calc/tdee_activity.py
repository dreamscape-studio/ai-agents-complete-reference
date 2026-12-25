#!/usr/bin/env python3
# tdee_activity.py
# Source: original (written for this reference collection; not collected from an external project)
# Author: ai-agents-complete-reference contributors
# Licence: MIT
# Source URL: none (original work)
# Usage: python3 tdee_activity.py --help
# Safety: local only; no network, no deletion, no external commands, no secrets;
#         print-only, writes nothing.
"""Total daily energy expenditure from BMR and activity factor.

Usage: python3 tdee_activity.py [--help] [options]
Runs with sensible demo defaults when called with no arguments.
Safety: offline, standard library only, print-only; no network, no
deletion, no secrets, and no writing outside stdout.
"""
import argparse


def run(a):
    tdee=a.bmr*a.activity_factor
    return f"tdee_kcal: {tdee:.0f}\ndeficit_500_target: {tdee-500:.0f}\nsurplus_300_target: {tdee+300:.0f}"


def main():
    p = argparse.ArgumentParser(description='Total daily energy expenditure from BMR and activity factor')
    p.add_argument("--bmr", type=float, default=1700, help='Basal metabolic rate kcal')
    p.add_argument("--activity-factor", type=float, default=1.55, help='1.2 sedentary to 1.9 athlete')
    a = p.parse_args()
    print(run(a))


if __name__ == "__main__":
    main()
