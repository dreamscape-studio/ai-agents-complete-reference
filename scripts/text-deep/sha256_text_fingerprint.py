#!/usr/bin/env python3
"""SHA-256 and SHA-1 fingerprints of a text

Usage: python3 sha256_text_fingerprint.py [--help] [options]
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
    import hashlib
    data=a.text.encode()
    return f"sha256: {hashlib.sha256(data).hexdigest()}\nsha1: {hashlib.sha1(data).hexdigest()}" 


def main():
    p = argparse.ArgumentParser(description='SHA-256 and SHA-1 fingerprints of a text')
    p.add_argument("--text", type=str, default='offline fingerprint demo', help='Text')
    a = p.parse_args()
    print(run(a))


if __name__ == "__main__":
    main()
