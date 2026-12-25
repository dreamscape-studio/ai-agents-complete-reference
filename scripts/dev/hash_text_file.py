#!/usr/bin/env python3
# hash_text_file.py
# Source: original (written for this reference collection; not collected from an external project)
# Author: ai-agents-complete-reference contributors
# Licence: MIT
# Source URL: none (original work)
# Usage: python3 hash_text_file.py --help
# Safety: local only; no network, no deletion, no external commands, no secrets;
#         writes only to an explicit --output path, otherwise prints to stdout.
"""Hash a file with a chosen algorithm (md5/sha1/sha256/sha512).

Safety: reads local input only, makes no network calls, runs no external
commands, asks for no secrets, and writes only when --output is given.
"""
import argparse, sys
from pathlib import Path
import hashlib

def emit(args, out):
    if not out.endswith("\n"):
        out += "\n"
    if getattr(args, "output", None):
        Path(args.output).write_text(out, encoding="utf-8")
    else:
        sys.stdout.write(out)

def transform(data, a):
    return "%s  (%d bytes, %s)" % (hashlib.new(a.algorithm, data).hexdigest(), len(data), a.algorithm)

def main():
    p = argparse.ArgumentParser(description='Hash a file with a chosen algorithm (md5/sha1/sha256/sha512).')
    p.add_argument("input", nargs="?", help="Input file, or omit / use - to read stdin as bytes")
    p.add_argument("--algorithm", choices=["md5", "sha1", "sha256", "sha512"], default="sha256",
                   help="Hash algorithm (default sha256)")
    p.add_argument("-o", "--output", help="Write result to this path instead of stdout")
    a = p.parse_args()
    data = Path(a.input).read_bytes() if a.input and a.input != "-" else sys.stdin.buffer.read()
    emit(a, transform(data, a))

if __name__ == "__main__":
    main()
