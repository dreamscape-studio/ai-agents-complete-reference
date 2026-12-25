#!/usr/bin/env python3
# predicted_adult_height.py
# Source: original (written for this reference collection; not collected from an external project)
# Author: ai-agents-complete-reference contributors
# Licence: MIT
# Source URL: none (original work)
# Usage: python3 predicted_adult_height.py --help
# Safety: local only; no network, no deletion, no external commands, no secrets;
#         print-only, writes nothing.
"""Mid-parental predicted adult height estimate.

Usage: python3 predicted_adult_height.py [--help] [options]
Runs with sensible demo defaults when called with no arguments.
Safety: offline, standard library only, print-only; no network, no
deletion, no secrets, and no writing outside stdout.
"""
import argparse


def run(a):
    mid=(a.father_cm+a.mother_cm)/2
    pred=mid+6.5 if a.sex.lower().startswith("b") else mid-6.5
    return f"mid_parental_cm: {mid:.1f}\npredicted_adult_height_cm: {pred:.1f}\ntypical_range_cm: {pred-8:.0f} to {pred+8:.0f}"


def main():
    p = argparse.ArgumentParser(description='Mid-parental predicted adult height estimate')
    p.add_argument("--father-cm", type=float, default=178, help='Father height cm')
    p.add_argument("--mother-cm", type=float, default=165, help='Mother height cm')
    p.add_argument("--sex", type=str, default='boy', help='boy or girl')
    a = p.parse_args()
    print(run(a))


if __name__ == "__main__":
    main()
