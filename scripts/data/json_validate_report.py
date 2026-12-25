#!/usr/bin/env python3
# json_validate_report.py
# Source: original (written for this reference collection; not collected from an external project)
# Author: ai-agents-complete-reference contributors
# Licence: MIT
# Source URL: none (original work)
# Usage: python3 json_validate_report.py --help
# Safety: local only; no network, no deletion, no external commands, no secrets;
#         writes only to an explicit --output path, otherwise prints to stdout.
"""Validate JSON and report its top-level type and size.

Safety: reads local input only, makes no network calls, runs no external
commands, asks for no secrets, and writes only when --output is given.
"""
import argparse, sys
from pathlib import Path
import json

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
    try:
        data = json.loads(text)
    except json.JSONDecodeError as e:
        return "valid: no\nerror: %s" % e
    kind = type(data).__name__
    size = len(data) if isinstance(data, (list, dict, str)) else 1
    return "valid: yes\ntop_level_type: %s\ntop_level_size: %d\ncharacters: %d" % (kind, size, len(text))

def main():
    p = argparse.ArgumentParser(description='Validate JSON and report its top-level type and size.')
    p.add_argument("input", nargs="?", help="Input file, or omit / use - to read stdin")
    p.add_argument("-o", "--output", help="Write result to this path instead of stdout")
    a = p.parse_args()
    emit(a, transform(read_input(a), a))

if __name__ == "__main__":
    main()
