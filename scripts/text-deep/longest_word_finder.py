#!/usr/bin/env python3
# longest_word_finder.py
# Source: original (written for this reference collection; not collected from an external project)
# Author: ai-agents-complete-reference contributors
# Licence: MIT
# Source URL: none (original work)
# Usage: python3 longest_word_finder.py --help
# Safety: local only; no network, no deletion, no external commands, no secrets;
#         print-only, writes nothing.
"""Longest and shortest words in a text.

Usage: python3 longest_word_finder.py [--help] [options]
Runs with sensible demo defaults when called with no arguments.
Safety: offline, standard library only, print-only; no network, no
deletion, no secrets, and no writing outside stdout.
"""
import argparse


def run(a):
    import re
    words=re.findall(r"[A-Za-z]+",a.text)
    longest=max(words,key=len); shortest=min(words,key=len)
    return f"words: {len(words)}\nlongest: {longest} ({len(longest)})\nshortest: {shortest} ({len(shortest)})\naverage_length: {sum(len(w) for w in words)/len(words):.1f}"


def main():
    p = argparse.ArgumentParser(description='Longest and shortest words in a text')
    p.add_argument("--text", type=str, default='A journey of a thousand miles begins with a single step', help='Text to analyse')
    a = p.parse_args()
    print(run(a))


if __name__ == "__main__":
    main()
