#!/usr/bin/env python3
# vocabulary_retention_estimate.py
# Source: original (written for this reference collection; not collected from an external project)
# Author: ai-agents-complete-reference contributors
# Licence: MIT
# Source URL: none (original work)
# Usage: python3 vocabulary_retention_estimate.py --help
# Safety: local only; no network, no deletion, no external commands, no secrets;
#         print-only, writes nothing.
"""Words retained after review sessions at a retention rate.

Usage: python3 vocabulary_retention_estimate.py [--help] [options]
Runs with sensible demo defaults when called with no arguments.
Safety: offline, standard library only, print-only; no network, no
deletion, no secrets, and no writing outside stdout.
"""
import argparse


def run(a):
    effective=a.words_learned*(1-(1-a.retention_percent/100)**(a.reviews+1))
    return f"words_learned: {a.words_learned}\nestimated_retained_after_reviews: {effective:.0f}\nretention_percent: {effective/a.words_learned*100:.1f}"


def main():
    p = argparse.ArgumentParser(description='Words retained after review sessions at a retention rate')
    p.add_argument("--words-learned", type=int, default=500, help='Words learned')
    p.add_argument("--retention-percent", type=float, default=80, help='Retention per review percent')
    p.add_argument("--reviews", type=int, default=3, help='Review rounds')
    a = p.parse_args()
    print(run(a))


if __name__ == "__main__":
    main()
