#!/usr/bin/env python3
# exam_countdown_pace.py
# Source: original (written for this reference collection; not collected from an external project)
# Author: ai-agents-complete-reference contributors
# Licence: MIT
# Source URL: none (original work)
# Usage: python3 exam_countdown_pace.py --help
# Safety: local only; no network, no deletion, no external commands, no secrets;
#         print-only, writes nothing.
"""Topics per day with revision buffer before an exam.

Usage: python3 exam_countdown_pace.py [--help] [options]
Runs with sensible demo defaults when called with no arguments.
Safety: offline, standard library only, print-only; no network, no
deletion, no secrets, and no writing outside stdout.
"""
import argparse


def run(a):
    study_days=a.days_until_exam-a.revision_days
    return f"study_days: {study_days}\ntopics_per_day: {a.topics/study_days:.2f}\nrevision_days: {a.revision_days}"


def main():
    p = argparse.ArgumentParser(description='Topics per day with revision buffer before an exam')
    p.add_argument("--topics", type=int, default=30, help='Topics')
    p.add_argument("--days-until-exam", type=int, default=20, help='Days until exam')
    p.add_argument("--revision-days", type=int, default=4, help='Days reserved for revision')
    a = p.parse_args()
    print(run(a))


if __name__ == "__main__":
    main()
