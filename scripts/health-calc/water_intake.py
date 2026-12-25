#!/usr/bin/env python3
# water_intake.py
# Source: original (written for this reference collection; not collected from an external project)
# Author: ai-agents-complete-reference contributors
# Licence: MIT
# Source URL: none (original work)
# Usage: python3 water_intake.py --help
# Safety: local only; no network, no deletion, no external commands, no secrets;
#         print-only, writes nothing.
"""Daily water guideline from body weight and exercise.

Usage: python3 water_intake.py [--help] [options]
Runs with sensible demo defaults when called with no arguments.
Safety: offline, standard library only, print-only; no network, no
deletion, no secrets, and no writing outside stdout.
"""
import argparse


def run(a):
    base=a.weight_kg*35; extra=a.exercise_minutes/30*350; total=base+extra
    return f"base_ml: {base:.0f}\nexercise_extra_ml: {extra:.0f}\ntotal_ml: {total:.0f}\ntotal_litres: {total/1000:.2f}\nglasses_250ml: {total/250:.1f}"


def main():
    p = argparse.ArgumentParser(description='Daily water guideline from body weight and exercise')
    p.add_argument("--weight-kg", type=float, default=75, help='Weight in kg')
    p.add_argument("--exercise-minutes", type=float, default=45, help='Exercise minutes per day')
    a = p.parse_args()
    print(run(a))


if __name__ == "__main__":
    main()
