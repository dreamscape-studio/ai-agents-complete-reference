#!/usr/bin/env python3
# blood_pressure_category.py
# Source: original (written for this reference collection; not collected from an external project)
# Author: ai-agents-complete-reference contributors
# Licence: MIT
# Source URL: none (original work)
# Usage: python3 blood_pressure_category.py --help
# Safety: local only; no network, no deletion, no external commands, no secrets;
#         print-only, writes nothing.
"""Plain category for a blood-pressure reading.

Usage: python3 blood_pressure_category.py [--help] [options]
Runs with sensible demo defaults when called with no arguments.
Safety: offline, standard library only, print-only; no network, no
deletion, no secrets, and no writing outside stdout.
"""
import argparse


def run(a):
    s,d=a.systolic,a.diastolic
    cat="normal" if s<120 and d<80 else "elevated" if s<130 and d<80 else "stage 1 high" if s<140 or d<90 else "stage 2 high"
    return f"reading: {s}/{d} mmHg\ncategory: {cat}\nnote: general information only, not medical advice"


def main():
    p = argparse.ArgumentParser(description='Plain category for a blood-pressure reading')
    p.add_argument("--systolic", type=int, default=118, help='Systolic mmHg')
    p.add_argument("--diastolic", type=int, default=76, help='Diastolic mmHg')
    a = p.parse_args()
    print(run(a))


if __name__ == "__main__":
    main()
