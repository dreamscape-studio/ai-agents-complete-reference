#!/usr/bin/env python3
# initials_and_acronym.py
# Source: original (written for this reference collection; not collected from an external project)
# Author: ai-agents-complete-reference contributors
# Licence: MIT
# Source URL: none (original work)
# Usage: python3 initials_and_acronym.py --help
# Safety: local only; no network, no deletion, no external commands, no secrets;
#         print-only, writes nothing.
"""Initials and acronym from a phrase or name.

Usage: python3 initials_and_acronym.py [--help] [options]
Runs with sensible demo defaults when called with no arguments.
Safety: offline, standard library only, print-only; no network, no
deletion, no secrets, and no writing outside stdout.
"""
import argparse


def run(a):
    import re
    words=re.findall(r"[A-Za-z]+",a.text)
    initials="".join(w[0].upper() for w in words)
    significant="".join(w[0].upper() for w in words if w.lower() not in {"and","of","the","for","a","an"})
    return f"words: {len(words)}\ninitials: {initials}\nacronym_skipping_small_words: {significant}"


def main():
    p = argparse.ArgumentParser(description='Initials and acronym from a phrase or name')
    p.add_argument("--text", type=str, default='National Aeronautics and Space Administration', help='Phrase or name')
    a = p.parse_args()
    print(run(a))


if __name__ == "__main__":
    main()
