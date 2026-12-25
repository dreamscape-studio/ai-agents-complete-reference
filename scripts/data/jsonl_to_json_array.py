#!/usr/bin/env python3
# jsonl_to_json_array.py
# Source: original (written for this reference collection; not collected from an external project)
# Author: ai-agents-complete-reference contributors
# Licence: MIT
# Source URL: none (original work)
# Usage: python3 jsonl_to_json_array.py --help
# Safety: local only; no network, no deletion, no external commands, no secrets;
#         writes only to an explicit --output path, otherwise prints to stdout.
"""Convert JSON Lines (one JSON value per line) to a JSON array.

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
    items = []
    for i, ln in enumerate(text.splitlines(), 1):
        if ln.strip():
            try:
                items.append(json.loads(ln))
            except json.JSONDecodeError as e:
                raise SystemExit("error: line %d is not valid JSON: %s" % (i, e))
    return json.dumps(items, indent=2, ensure_ascii=False)

def main():
    p = argparse.ArgumentParser(description='Convert JSON Lines (one JSON value per line) to a JSON array.')
    p.add_argument("input", nargs="?", help="Input file, or omit / use - to read stdin")
    p.add_argument("-o", "--output", help="Write result to this path instead of stdout")
    a = p.parse_args()
    emit(a, transform(read_input(a), a))

if __name__ == "__main__":
    main()
