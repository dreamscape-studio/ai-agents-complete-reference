#!/usr/bin/env python3
# bmi_category.py
# Source: original (written for this reference collection; not collected from an external project)
# Author: ai-agents-complete-reference contributors
# Licence: MIT
# Source URL: none (original work)
# Usage: python3 bmi_category.py --help
# Safety: local only; no network, no deletion, no external commands, no secrets;
#         print-only, writes nothing.
"""Body mass index and its standard category.

Usage: python3 bmi_category.py [--help] [options]
Runs with sensible demo defaults when called with no arguments.
Safety: offline, standard library only, print-only; no network, no
deletion, no secrets, and no writing outside stdout.
"""
import argparse


def run(a):
    bmi=a.weight_kg/a.height_m**2
    cat="underweight" if bmi<18.5 else "healthy" if bmi<25 else "overweight" if bmi<30 else "obese"
    return f"bmi: {bmi:.1f}\ncategory: {cat}\nhealthy_weight_range_kg: {18.5*a.height_m**2:.1f} to {24.9*a.height_m**2:.1f}"


def main():
    p = argparse.ArgumentParser(description='Body mass index and its standard category')
    p.add_argument("--weight-kg", type=float, default=75, help='Weight in kg')
    p.add_argument("--height-m", type=float, default=1.75, help='Height in metres')
    a = p.parse_args()
    print(run(a))


if __name__ == "__main__":
    main()
