#!/usr/bin/env python3
# semantic_version_bump.py
# Source: original (written for this reference collection; not collected from an external project)
# Author: ai-agents-complete-reference contributors
# Licence: MIT
# Source URL: none (original work)
# Usage: python3 semantic_version_bump.py --help
# Safety: local only; no network, no deletion, no external commands, no secrets;
#         writes only to an explicit --output path, otherwise prints to stdout.
"""Bump a semantic version (major, minor or patch).

Safety: reads local input only, makes no network calls, runs no external
commands, asks for no secrets, and writes only when --output is given.
"""
import argparse, sys
from pathlib import Path
import re

def emit(args, out):
    if not out.endswith("\n"):
        out += "\n"
    if getattr(args, "output", None):
        Path(args.output).write_text(out, encoding="utf-8")
    else:
        sys.stdout.write(out)

def run(a):
    m = re.fullmatch(r"v?(\d+)\.(\d+)\.(\d+)", a.version.strip())
    if not m:
        raise SystemExit("error: expected a version like 1.2.3")
    major, minor, patch = map(int, m.groups())
    if a.part == "major":
        major, minor, patch = major + 1, 0, 0
    elif a.part == "minor":
        minor, patch = minor + 1, 0
    else:
        patch += 1
    return "%d.%d.%d" % (major, minor, patch)

def main():
    p = argparse.ArgumentParser(description='Bump a semantic version (major, minor or patch).')
    p.add_argument("version", help="Version such as 1.2.3")
    p.add_argument("--part", choices=["major", "minor", "patch"], default="patch",
                   help="Which part to bump (default patch)")
    p.add_argument("-o", "--output", help="Write result to this path instead of stdout")
    a = p.parse_args()
    emit(a, run(a))

if __name__ == "__main__":
    main()
