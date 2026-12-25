#!/usr/bin/env python3
"""Mask email addresses and phone-like numbers in text for safe sharing

Usage: python3 mask_emails_phones_text.py [--help] [options]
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
    out=re.sub(r"([A-Za-z0-9._%+-])[A-Za-z0-9._%+-]*(@[A-Za-z0-9.-]+)",r"\1***\2",a.text)
    out=re.sub(r"\+?\d[\d ]{7,}\d",lambda m: "***"+re.sub(r"\D","",m.group())[-2:],out)
    return out


def main():
    p = argparse.ArgumentParser(description='Mask email addresses and phone-like numbers in text for safe sharing')
    p.add_argument("--text", type=str, default='mail me at jane.doe@example.com or call +20 100 123 4567 today', help='Text')
    a = p.parse_args()
    print(run(a))


if __name__ == "__main__":
    main()
