#!/usr/bin/env python3
# vowel_consonant_ratio.py
# Source: original (written for this reference collection; not collected from an external project)
# Author: ai-agents-complete-reference contributors
# Licence: MIT
# Source URL: none (original work)
# Usage: python3 vowel_consonant_ratio.py --help
# Safety: local only; no network, no deletion, no external commands, no secrets;
#         print-only, writes nothing.
"""Vowel and consonant counts and ratio.

Usage: python3 vowel_consonant_ratio.py [--help] [options]
Runs with sensible demo defaults when called with no arguments.
Safety: offline, standard library only, print-only; no network, no
deletion, no secrets, and no writing outside stdout.
"""
import argparse


def run(a):
    letters=[c for c in a.text.lower() if c.isalpha()]
    vowels=sum(1 for c in letters if c in "aeiou"); cons=len(letters)-vowels
    return f"letters: {len(letters)}\nvowels: {vowels}\nconsonants: {cons}\nvowel_percent: {vowels/len(letters)*100:.1f}"


def main():
    p = argparse.ArgumentParser(description='Vowel and consonant counts and ratio')
    p.add_argument("--text", type=str, default='Education is the passport to the future', help='Text to analyse')
    a = p.parse_args()
    print(run(a))


if __name__ == "__main__":
    main()
