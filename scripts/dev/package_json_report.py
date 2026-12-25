#!/usr/bin/env python3
# package_json_report.py
# Source: original (written for this reference collection; not collected from an external project)
# Author: ai-agents-complete-reference contributors
# Licence: MIT
# Source URL: none (original work)
# Usage: python3 package_json_report.py --help
# Safety: local only; no network, no deletion, no external commands, no secrets;
#         writes only to an explicit --output path, otherwise prints to stdout.
"""Summarise a package.json: name, version, scripts and dependency counts.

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
    if not isinstance(data, dict):
        raise SystemExit("error: package.json must be a JSON object")
    lines = ["name: %s" % data.get("name", "(unnamed)"),
             "version: %s" % data.get("version", "(none)"),
             "scripts: %s" % (", ".join(sorted(data.get("scripts", {}))) or "none"),
             "dependencies: %d" % len(data.get("dependencies", {})),
             "devDependencies: %d" % len(data.get("devDependencies", {}))]
    return "\n".join(lines)

def main():
    p = argparse.ArgumentParser(description='Summarise a package.json: name, version, scripts and dependency counts.')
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
