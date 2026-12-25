#!/usr/bin/env python3
# savings_goal_monthly.py
# Source: original (written for this reference collection; not collected from an external project)
# Author: ai-agents-complete-reference contributors
# Licence: MIT
# Source URL: none (original work)
# Usage: python3 savings_goal_monthly.py --help
# Safety: local only; no network, no deletion, no external commands, no secrets;
#         print-only, writes nothing.
"""Monthly saving needed to reach a goal with interest.

Usage: python3 savings_goal_monthly.py [--help] [options]
Runs with sensible demo defaults when called with no arguments.
Safety: offline, standard library only, print-only; no network, no
deletion, no secrets, and no writing outside stdout.
"""
import argparse


def run(a):
    r=a.annual_rate/100/12
    fv=a.current*(1+r)**a.months
    gap=max(0.0,a.target-fv)
    monthly=gap*r/((1+r)**a.months-1) if r else gap/a.months
    return f"future_value_of_current: {fv:.2f}\nremaining_gap: {gap:.2f}\nmonthly_saving_needed: {monthly:.2f}"


def main():
    p = argparse.ArgumentParser(description='Monthly saving needed to reach a goal with interest')
    p.add_argument("--target", type=float, default=10000, help='Goal amount')
    p.add_argument("--current", type=float, default=1000, help='Already saved')
    p.add_argument("--months", type=int, default=24, help='Months available')
    p.add_argument("--annual-rate", type=float, default=4, help='Annual interest percent')
    a = p.parse_args()
    print(run(a))


if __name__ == "__main__":
    main()
