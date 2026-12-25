#!/usr/bin/env python3
# shannon_entropy_file.py
# Source: original (written for this reference collection; not collected from an external project)
# Author: ai-agents-complete-reference contributors
# Licence: MIT
# Source URL: none (original work)
# Usage: python3 shannon_entropy_file.py --help
# Safety: local only; no network, no deletion, no external commands, no secrets;
#         writes only to an explicit --output path, otherwise prints to stdout.
"""Estimate Shannon entropy (bits per byte) of a file.

Safety: reads local input only, makes no network calls, runs no external
commands, asks for no secrets, and writes only when --output is given.
"""
import argparse, sys
from pathlib import Path
import math
from collections import Counter

def emit(args, out):
    if not out.endswith("\n"):
        out += "\n"
    if getattr(args, "output", None):
        Path(args.output).write_text(out, encoding="utf-8")
    else:
        sys.stdout.write(out)

def transform(data, a):
    if not data:
        return "bytes: 0\nentropy_bits_per_byte: 0.0000"
    counts = Counter(data)
    entropy = -sum((c / len(data)) * math.log2(c / len(data)) for c in counts.values())
    return "bytes: %d\ndistinct_bytes: %d\nentropy_bits_per_byte: %.4f" % (
        len(data), len(counts), entropy)

def main():
    p = argparse.ArgumentParser(description='Estimate Shannon entropy (bits per byte) of a file.')
    p.add_argument("input", nargs="?", help="Input file, or omit / use - to read stdin as bytes")
    p.add_argument("-o", "--output", help="Write result to this path instead of stdout")
    a = p.parse_args()
    data = Path(a.input).read_bytes() if a.input and a.input != "-" else sys.stdin.buffer.read()
    emit(a, transform(data, a))

if __name__ == "__main__":
    main()
