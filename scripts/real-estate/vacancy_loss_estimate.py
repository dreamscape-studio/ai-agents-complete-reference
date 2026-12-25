#!/usr/bin/env python3
# vacancy_loss_estimate.py
# Source: original (written for this reference collection; not collected from an external project)
# Author: ai-agents-complete-reference contributors
# Licence: MIT
# Source URL: none (original work)
# Usage: python3 vacancy_loss_estimate.py --help
# Safety: local only; no network, no deletion, no external commands, no secrets;
#         print-only, writes nothing.
"""Expected vacancy loss for a rental.

Usage: python3 vacancy_loss_estimate.py [--help] [options]
Runs with sensible demo defaults when called with no arguments.
Safety: offline, standard library only, print-only; no network, no
deletion, no secrets, and no writing outside stdout.
"""
import argparse


def run(a):
    loss=a.monthly_rent*12*a.vacancy_weeks/52
    return f"annual_vacancy_loss: {loss:.2f}\neffective_annual_rent: {a.monthly_rent*12-loss:.2f}\nvacancy_rate_percent: {a.vacancy_weeks/52*100:.1f}"


def main():
    p = argparse.ArgumentParser(description='Expected vacancy loss for a rental')
    p.add_argument("--monthly-rent", type=float, default=2400, help='Monthly rent')
    p.add_argument("--vacancy-weeks", type=float, default=3, help='Vacant weeks per year')
    a = p.parse_args()
    print(run(a))


if __name__ == "__main__":
    main()
