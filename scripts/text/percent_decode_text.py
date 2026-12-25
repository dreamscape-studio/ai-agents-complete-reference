#!/usr/bin/env python3
# percent_decode_text.py
# Source: original (written for this reference collection; not collected from an external project)
# Author: ai-agents-complete-reference contributors
# Licence: MIT
# Source URL: none (original work)
# Usage: python3 percent_decode_text.py --help
# Safety: local only; no network, no deletion, no external commands, no secrets;
#         writes only to an explicit --output path, otherwise prints to stdout.
"""Decode percent-encoded text (UTF-8).

Safety: reads local input only, makes no network calls, runs no external
commands, asks for no secrets, and writes only when --output is given.
"""
import argparse, sys
from pathlib import Path


def emit(args, out):
    if not out.endswith("\n"):
        out += "\n"
    if getattr(args, "output", None):
        Path(args.output).write_text(out, encoding="utf-8")
    else:
        sys.stdout.write(out)

def read_input(args):
    if getattr(args, "input", None) and args.input != "-":
        return Path(args.input).read_text(encoding="utf-8-sig", errors="replace")
    return sys.stdin.read()

def transform(text, a):
    s, out, i = text.strip(), bytearray(), 0
    while i < len(s):
        if s[i] == "%" and i + 2 < len(s) + 1 and i + 3 <= len(s):
            try:
                out.append(int(s[i+1:i+3], 16)); i += 3; continue
            except ValueError:
                pass
        out.extend(s[i].encode("utf-8")); i += 1
    return out.decode("utf-8", errors="replace")

def main():
    p = argparse.ArgumentParser(description='Decode percent-encoded text (UTF-8).')
    p.add_argument("input", nargs="?", help="Input file, or omit / use - to read stdin")
    p.add_argument("-o", "--output", help="Write result to this path instead of stdout")
    a = p.parse_args()
    emit(a, transform(read_input(a), a))

if __name__ == "__main__":
    main()
