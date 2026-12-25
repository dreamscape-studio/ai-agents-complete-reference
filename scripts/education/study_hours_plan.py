#!/usr/bin/env python3
# study_hours_plan.py
# Source: original (written for this reference collection; not collected from an external project)
# Author: ai-agents-complete-reference contributors
# Licence: MIT
# Source URL: none (original work)
# Usage: python3 study_hours_plan.py --help
# Safety: local only; no network, no deletion, no external commands, no secrets;
#         print-only, writes nothing.
"""Daily study hours to cover material before an exam.

Usage: python3 study_hours_plan.py [--help] [options]
Runs with sensible demo defaults when called with no arguments.
Safety: offline, standard library only, print-only; no network, no
deletion, no secrets, and no writing outside stdout.
"""
import argparse


def run(a):
    total=a.topics*a.hours_per_topic
    return f"total_hours: {total:.1f}\nhours_per_day: {total/a.days:.2f}\ntopics_per_day: {a.topics/a.days:.1f}"


def main():
    p = argparse.ArgumentParser(description='Daily study hours to cover material before an exam')
    p.add_argument("--topics", type=int, default=24, help='Topics to cover')
    p.add_argument("--hours-per-topic", type=float, default=1.5, help='Hours per topic')
    p.add_argument("--days", type=int, default=12, help='Days available')
    a = p.parse_args()
    print(run(a))


if __name__ == "__main__":
    main()
