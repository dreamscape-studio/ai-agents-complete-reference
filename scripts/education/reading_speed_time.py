#!/usr/bin/env python3
# reading_speed_time.py
# Source: original (written for this reference collection; not collected from an external project)
# Author: ai-agents-complete-reference contributors
# Licence: MIT
# Source URL: none (original work)
# Usage: python3 reading_speed_time.py --help
# Safety: local only; no network, no deletion, no external commands, no secrets;
#         print-only, writes nothing.
"""Time to read a book at a given reading speed.

Usage: python3 reading_speed_time.py [--help] [options]
Runs with sensible demo defaults when called with no arguments.
Safety: offline, standard library only, print-only; no network, no
deletion, no secrets, and no writing outside stdout.
"""
import argparse


def run(a):
    words=a.pages*a.words_per_page; minutes=words/a.wpm
    return f"total_words: {words}\nreading_hours: {minutes/60:.1f}\ndays_at_45_min: {minutes/45:.1f}"


def main():
    p = argparse.ArgumentParser(description='Time to read a book at a given reading speed')
    p.add_argument("--pages", type=int, default=320, help='Pages')
    p.add_argument("--words-per-page", type=int, default=300, help='Words per page')
    p.add_argument("--wpm", type=float, default=220, help='Reading speed words per minute')
    a = p.parse_args()
    print(run(a))


if __name__ == "__main__":
    main()
