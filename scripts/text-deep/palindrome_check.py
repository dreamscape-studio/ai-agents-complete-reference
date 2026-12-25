#!/usr/bin/env python3
# palindrome_check.py
# Source: original (written for this reference collection; not collected from an external project)
# Author: ai-agents-complete-reference contributors
# Licence: MIT
# Source URL: none (original work)
# Usage: python3 palindrome_check.py --help
# Safety: local only; no network, no deletion, no external commands, no secrets;
#         print-only, writes nothing.
"""Check whether text reads the same backwards.

Usage: python3 palindrome_check.py [--help] [options]
Runs with sensible demo defaults when called with no arguments.
Safety: offline, standard library only, print-only; no network, no
deletion, no secrets, and no writing outside stdout.
"""
import argparse


def run(a):
    import re
    clean=re.sub(r"[^a-z0-9]","",a.text.lower())
    return f"cleaned: {clean}\nis_palindrome: {clean==clean[::-1]}\nlength: {len(clean)}"


def main():
    p = argparse.ArgumentParser(description='Check whether text reads the same backwards')
    p.add_argument("--text", type=str, default='Never odd or even', help='Text to check')
    a = p.parse_args()
    print(run(a))


if __name__ == "__main__":
    main()
