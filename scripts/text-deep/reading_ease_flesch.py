#!/usr/bin/env python3
# reading_ease_flesch.py
# Source: original (written for this reference collection; not collected from an external project)
# Author: ai-agents-complete-reference contributors
# Licence: MIT
# Source URL: none (original work)
# Usage: python3 reading_ease_flesch.py --help
# Safety: local only; no network, no deletion, no external commands, no secrets;
#         print-only, writes nothing.
"""Flesch reading ease of a sample text.

Usage: python3 reading_ease_flesch.py [--help] [options]
Runs with sensible demo defaults when called with no arguments.
Safety: offline, standard library only, print-only; no network, no
deletion, no secrets, and no writing outside stdout.
"""
import argparse


def run(a):
    import re
    words=re.findall(r"[A-Za-z]+",a.text); sentences=max(1,len(re.findall(r"[.!?]",a.text)))
    def syll(w):
        groups=len(re.findall(r"[aeiouy]+",w.lower())); return max(1,groups-(1 if w.lower().endswith("e") and groups>1 else 0))
    syllables=sum(syll(w) for w in words)
    score=206.835-1.015*(len(words)/sentences)-84.6*(syllables/len(words))
    return f"words: {len(words)}\nsentences: {sentences}\nsyllables_estimate: {syllables}\nflesch_reading_ease: {score:.1f}"


def main():
    p = argparse.ArgumentParser(description='Flesch reading ease of a sample text')
    p.add_argument("--text", type=str, default='The quick brown fox jumps over the lazy dog. Reading simple text is easy and clear for everyone.', help='Text to score')
    a = p.parse_args()
    print(run(a))


if __name__ == "__main__":
    main()
