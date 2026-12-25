#!/usr/bin/env python3
# task_priority_score.py
# Source: original (written for this reference collection; not collected from an external project)
# Author: ai-agents-complete-reference contributors
# Licence: MIT
# Source URL: none (original work)
# Usage: python3 task_priority_score.py --help
# Safety: local only; no network, no deletion, no external commands, no secrets;
#         print-only, writes nothing.
"""Priority score from impact, urgency and effort.

Usage: python3 task_priority_score.py [--help] [options]
Runs with sensible demo defaults when called with no arguments.
Safety: offline, standard library only, print-only; no network, no
deletion, no secrets, and no writing outside stdout.
"""
import argparse


def run(a):
    score=(a.impact*2+a.urgency)*a.confidence/max(1.0,a.effort_hours)
    band="do now" if score>=3 else "schedule" if score>=1.5 else "defer or drop"
    return f"priority_score: {score:.2f}\nrecommendation: {band}"


def main():
    p = argparse.ArgumentParser(description='Priority score from impact, urgency and effort')
    p.add_argument("--impact", type=float, default=8, help='Impact 1-10')
    p.add_argument("--urgency", type=float, default=6, help='Urgency 1-10')
    p.add_argument("--effort-hours", type=float, default=4, help='Effort hours')
    p.add_argument("--confidence", type=float, default=0.8, help='Confidence 0-1')
    a = p.parse_args()
    print(run(a))


if __name__ == "__main__":
    main()
