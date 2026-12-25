#!/usr/bin/env python3
"""Guess language among English, Spanish, French and German by stopwords

Usage: python3 stopword_language_guess.py [--help] [options]
Runs with sensible demo defaults when called with no arguments.
Source: original
Licence: MIT
Safety: offline, standard library only, print-only; no network, no
deletion, no secrets, and no writing outside stdout.
"""
import argparse
import math
import re
import statistics
from collections import Counter
from datetime import date, timedelta


def run(a):
    langs={"English":{"the","and","is","in","of","to","are"},
    "Spanish":{"el","la","y","en","de","los","una"},
    "French":{"le","la","et","dans","de","les","une"},
    "German":{"der","die","und","in","das","ist","ein"}}
    w=re.findall(r"[a-zà-ÿ]+",a.text.lower())
    scores={k:sum(x in v for x in w) for k,v in langs.items()}
    best=max(scores,key=scores.get)
    return f"scores: {scores}\nbest guess: {best}" 


def main():
    p = argparse.ArgumentParser(description='Guess language among English, Spanish, French and German by stopwords')
    p.add_argument("--text", type=str, default='the cat and the dog are in the house', help='Text')
    a = p.parse_args()
    print(run(a))


if __name__ == "__main__":
    main()
