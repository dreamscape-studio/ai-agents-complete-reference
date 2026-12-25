#!/usr/bin/env python3
"""Punycode (IDNA) encoding of an internationalised domain label

Usage: python3 punycode_domain_encode.py [--help] [options]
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
    enc=a.domain.encode("idna").decode(); dec=enc.encode().decode("idna")
    return f"unicode: {a.domain}\npunycode: {enc}\ndecoded: {dec}" 


def main():
    p = argparse.ArgumentParser(description='Punycode (IDNA) encoding of an internationalised domain label')
    p.add_argument("--domain", type=str, default='münchen.example', help='Domain name')
    a = p.parse_args()
    print(run(a))


if __name__ == "__main__":
    main()
