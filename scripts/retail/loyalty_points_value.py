#!/usr/bin/env python3
# loyalty_points_value.py
# Source: original (written for this reference collection; not collected from an external project)
# Author: ai-agents-complete-reference contributors
# Licence: MIT
# Source URL: none (original work)
# Usage: python3 loyalty_points_value.py --help
# Safety: local only; no network, no deletion, no external commands, no secrets;
#         print-only, writes nothing.
"""Value of loyalty points and points needed for a reward.

Usage: python3 loyalty_points_value.py [--help] [options]
Runs with sensible demo defaults when called with no arguments.
Safety: offline, standard library only, print-only; no network, no
deletion, no secrets, and no writing outside stdout.
"""
import argparse


def run(a):
    value=a.points*a.value_per_point
    return f"points_value: {value:.2f}\npoints_needed_for_reward: {a.reward_cost/a.value_per_point:.0f}\nshortfall_points: {max(0,a.reward_cost/a.value_per_point-a.points):.0f}"


def main():
    p = argparse.ArgumentParser(description='Value of loyalty points and points needed for a reward')
    p.add_argument("--points", type=int, default=12400, help='Points balance')
    p.add_argument("--value-per-point", type=float, default=0.01, help='Value per point')
    p.add_argument("--reward-cost", type=float, default=150, help='Reward price')
    a = p.parse_args()
    print(run(a))


if __name__ == "__main__":
    main()
