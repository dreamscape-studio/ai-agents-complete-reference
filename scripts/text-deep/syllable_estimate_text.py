#!/usr/bin/env python3
# syllable_estimate_text.py
# Source: original (written for this reference collection; not collected from an external project)
# Author: ai-agents-complete-reference contributors
# Licence: MIT
# Source URL: none (original work)
# Usage: python3 syllable_estimate_text.py --help
# Safety: local only; no network, no deletion, no external commands, no secrets;
#         print-only, writes nothing.
"""Estimate syllables and reading time aloud.

Usage: python3 syllable_estimate_text.py [--help] [options]
Runs with sensible demo defaults when called with no arguments.
Safety: offline, standard library only, print-only; no network, no
deletion, no secrets, and no writing outside stdout.
"""
import argparse


def run(a):
    import re
    words=re.findall(r"[A-Za-z]+",a.text)
    def syll(w):
        groups=len(re.findall(r"[aeiouy]+",w.lower())); return max(1,groups-(1 if w.lower().endswith("e") and groups>1 else 0))
    total=sum(syll(w) for w in words)
    return f"words: {len(words)}\nsyllables_estimate: {total}\nsyllables_per_word: {total/len(words):.2f}\nread_aloud_seconds_at_150wpm: {len(words)/150*60:.0f}"


def main():
    p = argparse.ArgumentParser(description='Estimate syllables and reading time aloud')
    p.add_argument("--text", type=str, default='Reading aloud helps memory and understanding of difficult material', help='Text to analyse')
    a = p.parse_args()
    print(run(a))


if __name__ == "__main__":
    main()
