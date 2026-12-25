#!/usr/bin/env python3
# json_merge_objects.py
# Source: original (written for this reference collection; not collected from an external project)
# Author: ai-agents-complete-reference contributors
# Licence: MIT
# Source URL: none (original work)
# Usage: python3 json_merge_objects.py --help
# Safety: local only; no network, no deletion, no external commands, no secrets;
#         writes only to an explicit --output path, otherwise prints to stdout.
"""Shallow-merge two JSON objects; second file wins, conflicts are reported.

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

def add_args(p):
    p.add_argument("first", help="First JSON object file")
    p.add_argument("second", help="Second JSON object file (wins on conflicts)")
def load(path):
    data = json.loads(Path(path).read_text(encoding="utf-8-sig"))
    if not isinstance(data, dict):
        raise SystemExit("error: %s is not a JSON object" % path)
    return data
def run(a):
    merged = dict(load(a.first))
    second = load(a.second)
    conflicts = sorted(k for k in second if k in merged and merged[k] != second[k])
    merged.update(second)
    note = "# conflicts resolved in favour of second file: %s\n" % (", ".join(conflicts) or "none")
    return note + json.dumps(merged, indent=2, sort_keys=True, ensure_ascii=False)

def main():
    p = argparse.ArgumentParser(description='Shallow-merge two JSON objects; second file wins, conflicts are reported.')
    if "add_args" in globals():
        add_args(p)
    p.add_argument("-o", "--output", help="Write result to this path instead of stdout")
    a = p.parse_args()
    emit(a, run(a))

if __name__ == "__main__":
    main()
