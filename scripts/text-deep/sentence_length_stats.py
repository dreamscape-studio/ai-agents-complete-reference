#!/usr/bin/env python3
# sentence_length_stats.py
# Source: original (written for this reference collection; not collected from an external project)
# Author: ai-agents-complete-reference contributors
# Licence: MIT
# Source URL: none (original work)
# Usage: python3 sentence_length_stats.py --help
# Safety: local only; no network, no deletion, no external commands, no secrets;
#         print-only, writes nothing.
"""Sentence length statistics for a text.

Usage: python3 sentence_length_stats.py [--help] [options]
Runs with sensible demo defaults when called with no arguments.
Safety: offline, standard library only, print-only; no network, no
deletion, no secrets, and no writing outside stdout.
"""
import argparse


def run(a):
    import re,statistics
    parts=[p for p in re.split(r"[.!?]+",a.text) if p.strip()]
    lengths=[len(p.split()) for p in parts]
    return f"sentences: {len(lengths)}\nwords_per_sentence: {lengths}\nmean: {statistics.mean(lengths):.1f}\nlongest: {max(lengths)}\nshortest: {min(lengths)}"


def main():
    p = argparse.ArgumentParser(description='Sentence length statistics for a text')
    p.add_argument("--text", type=str, default='Short one. This sentence is a little longer than the first. A third sentence follows here now.', help='Text to analyse')
    a = p.parse_args()
    print(run(a))


if __name__ == "__main__":
    main()
