#!/usr/bin/env python3
# anagram_check.py
# Source: original (written for this reference collection; not collected from an external project)
# Author: ai-agents-complete-reference contributors
# Licence: MIT
# Source URL: none (original work)
# Usage: python3 anagram_check.py --help
# Safety: local only; no network, no deletion, no external commands, no secrets;
#         print-only, writes nothing.
"""Check whether two phrases are anagrams.

Usage: python3 anagram_check.py [--help] [options]
Runs with sensible demo defaults when called with no arguments.
Safety: offline, standard library only, print-only; no network, no
deletion, no secrets, and no writing outside stdout.
"""
import argparse


def run(a):
    import re
    from collections import Counter
    clean=lambda s: Counter(re.sub(r"[^a-z]","",s.lower()))
    return f"first: {a.first}\nsecond: {a.second}\nare_anagrams: {clean(a.first)==clean(a.second)}"


def main():
    p = argparse.ArgumentParser(description='Check whether two phrases are anagrams')
    p.add_argument("--first", type=str, default='listen', help='First phrase')
    p.add_argument("--second", type=str, default='silent', help='Second phrase')
    a = p.parse_args()
    print(run(a))


if __name__ == "__main__":
    main()
