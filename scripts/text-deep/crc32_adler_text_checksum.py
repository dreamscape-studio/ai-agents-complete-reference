#!/usr/bin/env python3
"""CRC32 and Adler-32 checksums of a text

Usage: python3 crc32_adler_text_checksum.py [--help] [options]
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
    import zlib
    data=a.text.encode()
    return f"bytes: {len(data)}\ncrc32: {zlib.crc32(data)&0xffffffff:08x}\nadler32: {zlib.adler32(data)&0xffffffff:08x}" 


def main():
    p = argparse.ArgumentParser(description='CRC32 and Adler-32 checksums of a text')
    p.add_argument("--text", type=str, default='offline checksum demo', help='Text')
    a = p.parse_args()
    print(run(a))


if __name__ == "__main__":
    main()
