#!/usr/bin/env python3
# permission_string_to_octal.py
# Source: original (written for this reference collection; not collected from an external project)
# Author: ai-agents-complete-reference contributors
# Licence: MIT
# Source URL: none (original work)
# Usage: python3 permission_string_to_octal.py --help
# Safety: local only; no network, no deletion, no external commands, no secrets;
#         writes only to an explicit --output path, otherwise prints to stdout.
"""Convert a permission string such as rwxr-xr-x to octal.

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

def run(a):
    s = a.perms.strip()
    if len(s) != 9 or any(c not in "rwx-" for c in s):
        raise SystemExit("error: expected 9 characters from rwx-")
    value = 0
    for i, ch in enumerate(s):
        if ch != "-":
            value |= 1 << (8 - i)
    return "%s = %s" % (s, oct(value)[2:].zfill(3))

def main():
    p = argparse.ArgumentParser(description='Convert a permission string such as rwxr-xr-x to octal.')
    p.add_argument("perms", help="Nine characters, e.g. rwxr-xr-x")
    p.add_argument("-o", "--output", help="Write result to this path instead of stdout")
    a = p.parse_args()
    emit(a, run(a))

if __name__ == "__main__":
    main()
