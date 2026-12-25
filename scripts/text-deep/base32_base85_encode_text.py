#!/usr/bin/env python3
"""Base32 and Base85 encodings of a text with round-trip check

Usage: python3 base32_base85_encode_text.py [--help] [options]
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
    import base64
    data=a.text.encode(); b32=base64.b32encode(data).decode(); b85=base64.b85encode(data).decode()
    return f"base32: {b32}\nbase85: {b85}\nround-trip ok: {base64.b32decode(b32)==data and base64.b85decode(b85)==data}" 


def main():
    p = argparse.ArgumentParser(description='Base32 and Base85 encodings of a text with round-trip check')
    p.add_argument("--text", type=str, default='offline encoding', help='Text')
    a = p.parse_args()
    print(run(a))


if __name__ == "__main__":
    main()
