#!/usr/bin/env python3
# json_type_counts.py
# Source: original (written for this reference collection; not collected from an external project)
# Author: ai-agents-complete-reference contributors
# Licence: MIT
# Source URL: none (original work)
# Usage: python3 json_type_counts.py --help
# Safety: local only; no network, no deletion, no external commands, no secrets;
#         writes only to an explicit --output path, otherwise prints to stdout.
"""Count JSON values by type and report maximum nesting depth.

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
    counts, max_depth = {}, [0]
    def walk(node, depth):
        max_depth[0] = max(max_depth[0], depth)
        kind = ("null" if node is None else "boolean" if isinstance(node, bool)
                else type(node).__name__)
        counts[kind] = counts.get(kind, 0) + 1
        if isinstance(node, dict):
            for v in node.values():
                walk(v, depth + 1)
        elif isinstance(node, list):
            for v in node:
                walk(v, depth + 1)
    walk(data, 1)
    lines = ["max_depth: %d" % max_depth[0]]
    lines += ["%s: %d" % kv for kv in sorted(counts.items())]
    return "\n".join(lines)

def main():
    p = argparse.ArgumentParser(description='Count JSON values by type and report maximum nesting depth.')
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
