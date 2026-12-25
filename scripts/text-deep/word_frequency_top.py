#!/usr/bin/env python3
# word_frequency_top.py
# Source: original (written for this reference collection; not collected from an external project)
# Author: ai-agents-complete-reference contributors
# Licence: MIT
# Source URL: none (original work)
# Usage: python3 word_frequency_top.py --help
# Safety: local only; no network, no deletion, no external commands, no secrets;
#         print-only, writes nothing.
"""Most frequent words in a text.

Usage: python3 word_frequency_top.py [--help] [options]
Runs with sensible demo defaults when called with no arguments.
Safety: offline, standard library only, print-only; no network, no
deletion, no secrets, and no writing outside stdout.
"""
import argparse


def run(a):
    import re
    from collections import Counter
    words=re.findall(r"[a-z]+",a.text.lower()); counts=Counter(words)
    lines=[f"total_words: {len(words)}",f"unique_words: {len(counts)}"]
    lines += [f"{w}: {c}" for w,c in counts.most_common(a.top)]
    return "\n".join(lines)


def main():
    p = argparse.ArgumentParser(description='Most frequent words in a text')
    p.add_argument("--text", type=str, default='the cat sat on the mat and the cat slept all day', help='Text to analyse')
    p.add_argument("--top", type=int, default=5, help='How many top words')
    a = p.parse_args()
    print(run(a))


if __name__ == "__main__":
    main()
