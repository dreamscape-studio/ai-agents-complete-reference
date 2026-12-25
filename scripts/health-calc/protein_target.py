#!/usr/bin/env python3
# protein_target.py
# Source: original (written for this reference collection; not collected from an external project)
# Author: ai-agents-complete-reference contributors
# Licence: MIT
# Source URL: none (original work)
# Usage: python3 protein_target.py --help
# Safety: local only; no network, no deletion, no external commands, no secrets;
#         print-only, writes nothing.
"""Daily protein target by goal and body weight.

Usage: python3 protein_target.py [--help] [options]
Runs with sensible demo defaults when called with no arguments.
Safety: offline, standard library only, print-only; no network, no
deletion, no secrets, and no writing outside stdout.
"""
import argparse


def run(a):
    total=a.weight_kg*a.grams_per_kg
    return f"protein_g_per_day: {total:.0f}\nper_meal_3_meals_g: {total/3:.0f}\nprotein_kcal: {total*4:.0f}"


def main():
    p = argparse.ArgumentParser(description='Daily protein target by goal and body weight')
    p.add_argument("--weight-kg", type=float, default=75, help='Weight in kg')
    p.add_argument("--grams-per-kg", type=float, default=1.8, help='Grams of protein per kg')
    a = p.parse_args()
    print(run(a))


if __name__ == "__main__":
    main()
