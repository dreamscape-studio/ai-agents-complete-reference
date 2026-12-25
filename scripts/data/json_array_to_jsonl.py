#!/usr/bin/env python3
# json_array_to_jsonl.py
# Source: original (written for this reference collection; not collected from an external project)
# Author: ai-agents-complete-reference contributors
# Licence: MIT
# Source URL: none (original work)
# Usage: python3 json_array_to_jsonl.py --help
# Safety: local only; no network, no deletion, no external commands, no secrets;
#         writes only to an explicit --output path, otherwise prints to stdout.
"""Convert a JSON array to JSON Lines (one value per line).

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

def transform(data, a):
    if not isinstance(data, list):
        raise SystemExit("error: expected a JSON array")
    return "\n".join(json.dumps(x, ensure_ascii=False) for x in data)

def main():
    p = argparse.ArgumentParser(description='Convert a JSON array to JSON Lines (one value per line).')
    p.add_argument("input", nargs="?", help="Input file, or omit / use - to read stdin")
    p.add_argument("-o", "--output", help="Write result to this path instead of stdout")
    a = p.parse_args()
    try:
        data = json.loads(read_input(a))
    except json.JSONDecodeError as e:
        raise SystemExit('error: invalid JSON: %s' % e)
    emit(a, transform(data, a))

if __name__ == "__main__":
    main()
