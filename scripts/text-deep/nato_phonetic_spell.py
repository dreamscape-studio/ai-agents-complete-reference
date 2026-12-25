#!/usr/bin/env python3
"""Spell a word in the NATO phonetic alphabet

Usage: python3 nato_phonetic_spell.py [--help] [options]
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
    nato=dict(zip("ABCDEFGHIJKLMNOPQRSTUVWXYZ","Alfa Bravo Charlie Delta Echo Foxtrot Golf Hotel India Juliett Kilo Lima Mike November Oscar Papa Quebec Romeo Sierra Tango Uniform Victor Whiskey Xray Yankee Zulu".split()))
    out=[nato.get(c.upper(),c) for c in a.word if not c.isspace()]
    return " ".join(out)


def main():
    p = argparse.ArgumentParser(description='Spell a word in the NATO phonetic alphabet')
    p.add_argument("--word", type=str, default='Offline42', help='Word or code')
    a = p.parse_args()
    print(run(a))


if __name__ == "__main__":
    main()
