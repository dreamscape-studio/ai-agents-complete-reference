#!/usr/bin/env python3
# step_calories.py
# Source: original (written for this reference collection; not collected from an external project)
# Author: ai-agents-complete-reference contributors
# Licence: MIT
# Source URL: none (original work)
# Usage: python3 step_calories.py --help
# Safety: local only; no network, no deletion, no external commands, no secrets;
#         print-only, writes nothing.
"""Calories and distance from a step count.

Usage: python3 step_calories.py [--help] [options]
Runs with sensible demo defaults when called with no arguments.
Safety: offline, standard library only, print-only; no network, no
deletion, no secrets, and no writing outside stdout.
"""
import argparse


def run(a):
    km=a.steps*a.stride_m/1000; kcal=km*a.weight_kg*0.9
    return f"distance_km: {km:.2f}\nestimated_kcal: {kcal:.0f}\npercent_of_10000_steps: {a.steps/100:.0f}"


def main():
    p = argparse.ArgumentParser(description='Calories and distance from a step count')
    p.add_argument("--steps", type=int, default=10000, help='Steps taken')
    p.add_argument("--weight-kg", type=float, default=75, help='Weight in kg')
    p.add_argument("--stride-m", type=float, default=0.75, help='Stride length metres')
    a = p.parse_args()
    print(run(a))


if __name__ == "__main__":
    main()
