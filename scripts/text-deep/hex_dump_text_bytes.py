#!/usr/bin/env python3
"""Hex dump of text bytes with offsets and ASCII gutter

Usage: python3 hex_dump_text_bytes.py [--help] [options]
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
    data=a.text.encode(); rows=[]
    for off in range(0,len(data),a.width):
        chunk=data[off:off+a.width]
        hexs=" ".join(f"{b:02x}" for b in chunk)
        asc="".join(chr(b) if 32<=b<127 else "." for b in chunk)
        rows.append(f"{off:08x}  {hexs:<{a.width*3}} |{asc}|")
    return "\n".join(rows)


def main():
    p = argparse.ArgumentParser(description='Hex dump of text bytes with offsets and ASCII gutter')
    p.add_argument("--text", type=str, default='Hello, offline world!', help='Text')
    p.add_argument("--width", type=int, default=16, help='Bytes per line')
    a = p.parse_args()
    print(run(a))


if __name__ == "__main__":
    main()
