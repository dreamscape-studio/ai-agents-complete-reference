#!/usr/bin/env python3
# bmr_mifflin.py
# Source: original (written for this reference collection; not collected from an external project)
# Author: ai-agents-complete-reference contributors
# Licence: MIT
# Source URL: none (original work)
# Usage: python3 bmr_mifflin.py --help
# Safety: local only; no network, no deletion, no external commands, no secrets;
#         print-only, writes nothing.
"""Basal metabolic rate by the Mifflin-St Jeor equation.

Usage: python3 bmr_mifflin.py [--help] [options]
Runs with sensible demo defaults when called with no arguments.
Safety: offline, standard library only, print-only; no network, no
deletion, no secrets, and no writing outside stdout.
"""
import argparse


def run(a):
    base=10*a.weight_kg+6.25*a.height_cm-5*a.age
    bmr=base+5 if a.sex.lower().startswith("m") else base-161
    return f"bmr_kcal_per_day: {bmr:.0f}\nsedentary_maintenance_x1.2: {bmr*1.2:.0f}"


def main():
    p = argparse.ArgumentParser(description='Basal metabolic rate by the Mifflin-St Jeor equation')
    p.add_argument("--weight-kg", type=float, default=75, help='Weight in kg')
    p.add_argument("--height-cm", type=float, default=175, help='Height in cm')
    p.add_argument("--age", type=int, default=30, help='Age in years')
    p.add_argument("--sex", type=str, default='male', help='male or female')
    a = p.parse_args()
    print(run(a))


if __name__ == "__main__":
    main()
