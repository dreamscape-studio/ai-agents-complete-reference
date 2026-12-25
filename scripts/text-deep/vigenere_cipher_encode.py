#!/usr/bin/env python3
"""Vigenere cipher encode and decode with a keyword

Usage: python3 vigenere_cipher_encode.py [--help] [options]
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
    t=re.sub(r"[^A-Z]","",a.text.upper()); k=re.sub(r"[^A-Z]","",a.key.upper())
    enc="".join(chr((ord(c)-65+ord(k[n%len(k)])-65)%26+65) for n,c in enumerate(t))
    dec="".join(chr((ord(c)-65-(ord(k[n%len(k)])-65))%26+65) for n,c in enumerate(enc))
    return f"ciphertext: {enc}\ndecoded check: {dec}" 


def main():
    p = argparse.ArgumentParser(description='Vigenere cipher encode and decode with a keyword')
    p.add_argument("--text", type=str, default='ATTACKATDAWN', help='Plaintext letters')
    p.add_argument("--key", type=str, default='LEMON', help='Keyword')
    a = p.parse_args()
    print(run(a))


if __name__ == "__main__":
    main()
