#!/usr/bin/env python3
# tuition_per_credit.py
# Source: original (written for this reference collection; not collected from an external project)
# Author: ai-agents-complete-reference contributors
# Licence: MIT
# Source URL: none (original work)
# Usage: python3 tuition_per_credit.py --help
# Safety: local only; no network, no deletion, no external commands, no secrets;
#         print-only, writes nothing.
"""Tuition breakdown per credit and per course.

Usage: python3 tuition_per_credit.py [--help] [options]
Runs with sensible demo defaults when called with no arguments.
Safety: offline, standard library only, print-only; no network, no
deletion, no secrets, and no writing outside stdout.
"""
import argparse


def run(a):
    return f"per_credit: {a.tuition/a.credits:.2f}\nper_course: {a.tuition/a.courses:.2f}\nper_week_15_weeks: {a.tuition/15:.2f}"


def main():
    p = argparse.ArgumentParser(description='Tuition breakdown per credit and per course')
    p.add_argument("--tuition", type=float, default=9000, help='Term tuition')
    p.add_argument("--credits", type=float, default=15, help='Credits taken')
    p.add_argument("--courses", type=int, default=5, help='Courses taken')
    a = p.parse_args()
    print(run(a))


if __name__ == "__main__":
    main()
