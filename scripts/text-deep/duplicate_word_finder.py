#!/usr/bin/env python3
# duplicate_word_finder.py
# Source: original (written for this reference collection; not collected from an external project)
# Author: ai-agents-complete-reference contributors
# Licence: MIT
# Source URL: none (original work)
# Usage: python3 duplicate_word_finder.py --help
# Safety: local only; no network, no deletion, no external commands, no secrets;
#         print-only, writes nothing.
"""Words repeated in a text, with counts.

Usage: python3 duplicate_word_finder.py [--help] [options]
Runs with sensible demo defaults when called with no arguments.
Safety: offline, standard library only, print-only; no network, no
deletion, no secrets, and no writing outside stdout.
"""
import argparse


def run(a):
    import re
    from collections import Counter
    counts=Counter(re.findall(r"[a-z]+",a.text.lower()))
    dupes={w:c for w,c in counts.items() if c>1}
    return f"unique_words: {len(counts)}\nduplicated_words: {dupes}\nextra_occurrences: {sum(c-1 for c in dupes.values())}"


def main():
    p = argparse.ArgumentParser(description='Words repeated in a text, with counts')
    p.add_argument("--text", type=str, default='the quick brown fox and the lazy dog and the fox', help='Text to analyse')
    a = p.parse_args()
    print(run(a))


if __name__ == "__main__":
    main()
