#!/usr/bin/env python3
# caesar_shift_preview.py
# Source: original (written for this reference collection; not collected from an external project)
# Author: ai-agents-complete-reference contributors
# Licence: MIT
# Source URL: none (original work)
# Usage: python3 caesar_shift_preview.py --help
# Safety: local only; no network, no deletion, no external commands, no secrets;
#         print-only, writes nothing.
"""Caesar-shift a text by a number of letters.

Usage: python3 caesar_shift_preview.py [--help] [options]
Runs with sensible demo defaults when called with no arguments.
Safety: offline, standard library only, print-only; no network, no
deletion, no secrets, and no writing outside stdout.
"""
import argparse


def run(a):
    out=[]
    for ch in a.text:
        if ch.isalpha():
            base=65 if ch.isupper() else 97
            out.append(chr((ord(ch)-base+a.shift)%26+base))
        else: out.append(ch)
    return f"original: {a.text}\nshifted: {''.join(out)}"


def main():
    p = argparse.ArgumentParser(description='Caesar-shift a text by a number of letters')
    p.add_argument("--text", type=str, default='Hello World', help='Text to shift')
    p.add_argument("--shift", type=int, default=3, help='Shift amount')
    a = p.parse_args()
    print(run(a))


if __name__ == "__main__":
    main()
